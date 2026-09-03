import json
import hashlib
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

# These adversarial integration tests were authored and accepted against this
# exact program-ledger state.  The executable, policy, and schemas under test
# are overlaid from ROOT below, but research packets/events remain pinned so a
# later scientific lifecycle transition cannot silently rewrite the fixture's
# starting stages.
CONTROL_PLANE_FIXTURE_BASE = "d3b85b901f3b078758bb408a0bf816104477eb32"


def run(cwd: Path, *args: str, expect: int | None = None) -> subprocess.CompletedProcess[str]:
    proc = subprocess.run(args, cwd=cwd, text=True, capture_output=True, check=False)
    if expect is not None and proc.returncode != expect:
        raise AssertionError(
            f"command returned {proc.returncode}, expected {expect}: {args}\nstdout={proc.stdout}\nstderr={proc.stderr}"
        )
    return proc


class ControlPlaneIntegrationTests(unittest.TestCase):
    # Only fixture construction is shared. Scenario working files, indexes,
    # refs, coordination buses, and every mutation-time CLI remain independent.
    @classmethod
    def setUpClass(cls):
        cls._fixture_directory = tempfile.TemporaryDirectory(prefix="foundation-fixture-")
        cls.addClassCleanup(cls._fixture_directory.cleanup)
        cls._fixture_source = cls.fixture_source_identity()
        cls._prepared_fixture = cls.build_fixture(
            Path(cls._fixture_directory.name), "prepared-baseline"
        )
        if cls.fixture_source_identity() != cls._fixture_source:
            raise AssertionError("fixture source changed during baseline preparation")
        cls._prepared_commit = run(
            cls._prepared_fixture, "git", "rev-parse", "HEAD", expect=0
        ).stdout.strip()
        cls._prepared_tree = run(
            cls._prepared_fixture, "git", "rev-parse", "HEAD^{tree}", expect=0
        ).stdout.strip()

    @staticmethod
    def fixture_source_identity():
        # Bind exact overlay membership, bytes and modes, not mtimes or HEAD
        # alone. The historical ledger remains pinned separately below.
        paths = [
            "foundationctl", "program/policy.json", "program/repositories.json",
            "program/schema", "program/living_mind/formal_candidates.json",
            "program/living_mind/formal_candidates.schema.json",
            "program/living_mind/work_registry.schema.json",
            "program/living_mind/intake.schema.json",
            "experiments/lm_core/command_center/work_slots.py",
            "experiments/lm_core/mechanisms.json",
            "experiments/lm_core/formalization/formal_candidate_checker.py",
            "experiments/lm_core/reconciliation/formal_map/formal_frontier_status.py",
            "experiments/lm_core/reconciliation/formal_map/formal_submission_cutover.json",
            "experiments/lm_core/reconciliation/formal_map/formal_submission_cutover.schema.json",
            "tests/test_foundationctl_integration.py",
        ]
        inventory = []
        for relative in paths:
            path = ROOT / relative
            members = [path, *sorted(path.rglob("*"))] if path.is_dir() else [path]
            for member in members:
                mode = member.lstat().st_mode
                if stat.S_ISDIR(mode):
                    digest = None
                elif stat.S_ISREG(mode):
                    digest = sha256_file(member)
                else:
                    raise AssertionError(f"unsafe fixture overlay: {member}")
                inventory.append((str(member.relative_to(ROOT)), mode, digest))
        return (
            str(ROOT.resolve()), CONTROL_PLANE_FIXTURE_BASE,
            run(ROOT, "git", "rev-parse", "HEAD", "HEAD^{tree}", expect=0).stdout,
            run(ROOT, "git", "for-each-ref", "--format=%(refname) %(objectname)", expect=0).stdout,
            tuple(inventory),
        )

    def clone_fixture(self, parent: Path, name: str) -> Path:
        if self.fixture_source_identity() != self._fixture_source:
            raise AssertionError("fixture source changed; start a fresh test job")
        baseline = self._prepared_fixture
        self.assertEqual(run(baseline, "git", "rev-parse", "HEAD", expect=0).stdout.strip(), self._prepared_commit)
        self.assertEqual(run(baseline, "git", "status", "--porcelain", expect=0).stdout, "")
        repo = parent / name
        # clone(ROOT), not clone(baseline): the latter drops ROOT's refs that
        # historical introduction checks inspect with git log --all.
        run(parent, "git", "clone", "--shared", "--no-checkout", str(ROOT), str(repo), expect=0)
        run(repo, "git", "fetch", "--no-tags", str(baseline), self._prepared_commit, expect=0)
        run(repo, "git", "checkout", "-B", f"codex/{name}", self._prepared_commit, expect=0)
        run(repo, "git", "config", "user.email", "foundation-test@example.invalid", expect=0)
        run(repo, "git", "config", "user.name", "Foundation Test", expect=0)
        self.assertEqual(run(repo, "git", "rev-parse", "HEAD^{tree}", expect=0).stdout.strip(), self._prepared_tree)
        self.assertEqual(run(repo, "git", "status", "--porcelain", expect=0).stdout, "")
        if self.fixture_source_identity() != self._fixture_source:
            raise AssertionError("fixture source changed during scenario cloning")
        # Keep the real per-repository strict boundary. This slice only removes
        # repeated overlay/binding/render work, not scenario authority checks.
        run(repo, "./foundationctl", "check", "--strict", expect=0)
        return repo

    @staticmethod
    def build_fixture(parent: Path, name: str) -> Path:
        repo = parent / name
        run(parent, "git", "clone", "--shared", str(ROOT), str(repo), expect=0)
        run(
            repo,
            "git",
            "checkout",
            "-B",
            f"codex/{name}",
            CONTROL_PLANE_FIXTURE_BASE,
            expect=0,
        )
        shutil.copy2(ROOT / "foundationctl", repo / "foundationctl")
        shutil.copy2(ROOT / "program/policy.json", repo / "program/policy.json")
        # Current foundationctl imports the deterministic Living Mind work-slot
        # projection at process start.  The historical fixture predates that
        # module, so overlay the executable's exact dependency rather than
        # accidentally testing a half-installed control plane.
        command_center = repo / "experiments/lm_core/command_center"
        command_center.mkdir(parents=True, exist_ok=True)
        shutil.copy2(
            ROOT / "experiments/lm_core/command_center/work_slots.py",
            command_center / "work_slots.py",
        )
        formal_map = repo / "experiments/lm_core/reconciliation/formal_map"
        formal_map.mkdir(parents=True, exist_ok=True)
        for filename in ("formal_frontier_status.py",):
            shutil.copy2(
                ROOT / "experiments/lm_core/reconciliation/formal_map" / filename,
                formal_map / filename,
            )
        (repo / "experiments/lm_core").mkdir(parents=True, exist_ok=True)
        shutil.copy2(
            ROOT / "experiments/lm_core/mechanisms.json",
            repo / "experiments/lm_core/mechanisms.json",
        )
        # Rendering with the current executable eagerly validates the formal
        # candidate registry.  Keep the historical packet/event graph pinned,
        # but overlay the exact current registry, schema, and committed checker
        # source as one indivisible authority dependency closure.
        formalization = repo / "experiments/lm_core/formalization"
        formalization.mkdir(parents=True, exist_ok=True)
        for relative_path in (
            "program/living_mind/formal_candidates.json",
            "program/living_mind/formal_candidates.schema.json",
            "experiments/lm_core/formalization/formal_candidate_checker.py",
        ):
            destination = repo / relative_path
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / relative_path, destination)
        # Current foundationctl treats the sovereign-root identities as part of
        # every control-plane replay.  This fixture intentionally preserves the
        # historical packet/event graph, but it must overlay the current roots
        # registry alongside the current executable, policy, and schemas.
        shutil.copy2(
            ROOT / "program/repositories.json",
            repo / "program/repositories.json",
        )
        shutil.copytree(
            ROOT / "program/schema",
            repo / "program/schema",
            dirs_exist_ok=True,
        )
        # This historical fixture predates the two Living Mind generated views.
        # Extend only its test-local OPS write boundary so the handoff command can
        # prove that all four destinations are leased atomically.
        control_packet_path = repo / "program/packets/OPS-CONTROL-PLANE.json"
        control_packet = json.loads(control_packet_path.read_text(encoding="utf-8"))
        for generated_path in (
            "generated/living_mind_status.md",
            "generated/living_mind_inventory.json",
        ):
            if generated_path not in control_packet["write_scope"]:
                control_packet["write_scope"].append(generated_path)
        control_packet_path.write_text(
            json.dumps(control_packet, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        run(repo, "git", "config", "user.email", "foundation-test@example.invalid", expect=0)
        run(repo, "git", "config", "user.name", "Foundation Test", expect=0)
        run(repo, "git", "add", "-A", expect=0)
        run(repo, "git", "commit", "--allow-empty", "-m", "second-round fixture", expect=0)
        # The control-plane fixture intentionally keeps its historical packet/event
        # state, but current foundationctl also requires the canonical Living Mind
        # ledger.  Bind an empty, creditless ledger to the fixture's immutable
        # architecture object rather than copying evidence from a foreign ancestry.
        fixture_commit = run(repo, "git", "rev-parse", "HEAD", expect=0).stdout.strip()
        architecture_path = repo / "program/architecture/living_mind.json"
        architecture_bytes = architecture_path.read_bytes()
        architecture_blob = run(
            repo,
            "git", "rev-parse", f"{fixture_commit}:program/architecture/living_mind.json",
            expect=0,
        ).stdout.strip()
        evidence = {
            "schema_version": 1,
            "id": "LM-EVIDENCE-V1",
            "authority": "creditless_reconciliation_only_no_claim_packet_capability_or_rung_credit",
            "architecture_binding": {
                "commit": fixture_commit,
                "path": "program/architecture/living_mind.json",
                "git_blob_oid": architecture_blob,
                "sha256": hashlib.sha256(architecture_bytes).hexdigest(),
                "bytes": len(architecture_bytes),
            },
            "records": [],
        }
        evidence_path = repo / "program/living_mind/evidence.json"
        evidence_path.parent.mkdir(parents=True, exist_ok=True)
        evidence_path.write_text(
            json.dumps(evidence, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        shutil.copy2(
            ROOT / "program/living_mind/work_registry.schema.json",
            repo / "program/living_mind/work_registry.schema.json",
        )
        shutil.copy2(
            ROOT / "program/living_mind/intake.schema.json",
            repo / "program/living_mind/intake.schema.json",
        )
        (repo / "program/living_mind/intake.json").write_text(
            json.dumps(
                {
                    "$schema": "intake.schema.json",
                    "schema_version": 1,
                    "id": "LM-INTAKE-REGISTRY",
                    "records": [],
                },
                indent=2,
                sort_keys=True,
            )
            + "\n",
            encoding="utf-8",
        )
        work_registry_path = repo / "program/living_mind/work_registry.json"
        work_registry_path.write_text(
            json.dumps(
                {
                    "$schema": "work_registry.schema.json",
                    "schema_version": 1,
                    "id": "LM-WORK-REGISTRY",
                    "max_active_claims": 1,
                    "concurrency_limits": {"infrastructure": 1},
                    "resource_limits": {"infrastructure": 1},
                    "commands": [],
                    "work_items": [],
                },
                indent=2,
                sort_keys=True,
            )
            + "\n",
            encoding="utf-8",
        )
        run(repo, "git", "add", str(evidence_path.relative_to(repo)), expect=0)
        run(repo, "git", "add", str(work_registry_path.relative_to(repo)), expect=0)
        run(
            repo,
            "git",
            "add",
            "program/living_mind/work_registry.schema.json",
            "program/living_mind/intake.json",
            "program/living_mind/intake.schema.json",
            expect=0,
        )
        run(repo, "git", "commit", "-m", "fixture: bind empty Living Mind ledgers", expect=0)
        # The formal cutover is an immutable, history-local boundary.  A copied
        # production manifest would name commits that deliberately do not exist
        # in this historical fixture, so introduce an exact empty-domain
        # cutover against the fixture's own current registry before rendering.
        cutover_base = run(repo, "git", "rev-parse", "HEAD", expect=0).stdout.strip()
        cutover_tree = run(
            repo, "git", "rev-parse", "HEAD^{tree}", expect=0
        ).stdout.strip()
        registry_relative = "generated/registry.yaml"
        registry_bytes = (repo / registry_relative).read_bytes()
        registry_blob = run(
            repo, "git", "rev-parse", f"{cutover_base}:{registry_relative}", expect=0
        ).stdout.strip()
        declarations = sorted(
            line.split(":", 1)[1].strip()
            for line in registry_bytes.decode("utf-8").splitlines()
            if line.startswith("  - decl:")
        )
        cutover = json.loads(
            (ROOT / "experiments/lm_core/reconciliation/formal_map/formal_submission_cutover.json")
            .read_text(encoding="utf-8")
        )
        cutover["base"] = {"commit": cutover_base, "tree": cutover_tree}
        cutover["legacy_registry"] = {
            "path": registry_relative,
            "git_blob_oid": registry_blob,
            "sha256": hashlib.sha256(registry_bytes).hexdigest(),
            "bytes": len(registry_bytes),
            "declaration_count": len(declarations),
            "projection_sha256": hashlib.sha256(
                json.dumps(
                    declarations, ensure_ascii=False, separators=(",", ":")
                ).encode("utf-8")
                + b"\n"
            ).hexdigest(),
        }
        cutover["legacy_submission_events"] = []
        cutover["legacy_formal_work_ids"] = []
        cutover_path = formal_map / "formal_submission_cutover.json"
        cutover_path.write_text(
            json.dumps(cutover, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        shutil.copy2(
            ROOT / "experiments/lm_core/reconciliation/formal_map/formal_submission_cutover.schema.json",
            formal_map / "formal_submission_cutover.schema.json",
        )
        local_cutover_schema_path = formal_map / "formal_submission_cutover.schema.json"
        local_cutover_schema = json.loads(
            local_cutover_schema_path.read_text(encoding="utf-8")
        )
        # This fixture has an intentionally empty formal-work domain.  Its
        # locally introduced immutable schema therefore permits the honest
        # empty legacy census; production's already-sealed nonempty census and
        # schema remain byte-untouched.
        for field in ("legacy_formal_work_ids", "legacy_submission_events"):
            local_cutover_schema["properties"][field].pop("minItems", None)
        local_cutover_schema_path.write_text(
            json.dumps(local_cutover_schema, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        run(
            repo,
            "git",
            "add",
            str(cutover_path.relative_to(repo)),
            str((formal_map / "formal_submission_cutover.schema.json").relative_to(repo)),
            expect=0,
        )
        run(repo, "git", "commit", "-m", "fixture: bind local formal cutover", expect=0)
        run(repo, "./foundationctl", "render", expect=0)
        run(repo, "git", "add", "generated", expect=0)
        run(repo, "git", "commit", "-m", "fixture: render current views", expect=0)
        run(repo, "./foundationctl", "check", "--strict", expect=0)
        return repo

    def test_prepared_fixture_preserves_history_views_and_scenario_isolation(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            first = self.clone_fixture(Path(tmp_text), "isolation-first")
            second = self.clone_fixture(Path(tmp_text), "isolation-second")
            for repo in (first, second):
                self.assertEqual(
                    run(repo, "git", "rev-parse", "HEAD", expect=0).stdout.strip(),
                    self._prepared_commit,
                )
                self.assertEqual(
                    run(repo, "git", "for-each-ref", "--format=%(refname) %(objectname)", "refs/remotes/origin", expect=0).stdout,
                    run(self._prepared_fixture, "git", "for-each-ref", "--format=%(refname) %(objectname)", "refs/remotes/origin", expect=0).stdout,
                )
                run(repo, "./foundationctl", "render", "--check", expect=0)
            files = [repo / "foundationctl" for repo in (first, second, self._prepared_fixture)]
            self.assertEqual(len({(path.stat().st_dev, path.stat().st_ino) for path in files}), 3)
            original = files[1].read_bytes()
            files[0].write_bytes(original + b"\n# isolated scenario mutation\n")
            self.assertEqual(files[1].read_bytes(), original)
            self.assertEqual(files[2].read_bytes(), original)
            marker = first / ".git/foundation-coordination-v1/isolation-marker"
            marker.parent.mkdir(parents=True, exist_ok=True)
            marker.write_text("first scenario only\n", encoding="utf-8")
            self.assertFalse((second / ".git/foundation-coordination-v1/isolation-marker").exists())
            self.assertFalse((self._prepared_fixture / ".git/foundation-coordination-v1/isolation-marker").exists())
            self.assertEqual(run(second, "git", "status", "--porcelain", expect=0).stdout, "")
            self.assertEqual(run(self._prepared_fixture, "git", "status", "--porcelain", expect=0).stdout, "")

    def start_control_plane_referee(self, repo: Path, report: str) -> str:
        start = run(
            repo,
            "./foundationctl", "session-start",
            "--actor", "fresh-control-plane-referee", "--provider", "other",
            "--packet", "OPS-CONTROL-PLANE", "--role", "built_rig_referee",
            "--mode", "write", "--path", report,
            "--path", "program/packets/OPS-CONTROL-PLANE.json",
            expect=0,
        )
        return start.stdout.splitlines()[0]

    def write_forged_referee_event(
        self,
        repo: Path,
        report: str,
        report_sha256: str,
        reviewed_commit: str,
    ) -> Path:
        core = {
            "schema_version": 1,
            "kind": "referee",
            "packet": "OPS-CONTROL-PLANE",
            "actor": "fresh-control-plane-referee",
            "at": "2000-01-01T00:00:00Z",
            "commit": reviewed_commit,
            "branch": run(repo, "git", "branch", "--show-current", expect=0).stdout.strip(),
            "payload": {
                "session": "forged-referee-session",
                "role": "built_rig_referee",
                "review_kind": "software",
                "verdict": "PASS",
                "report": report,
                "sha256": report_sha256,
                "summary": "forged receipt must fail closed",
                "reviewed_commit": reviewed_commit,
                "artifact_receipt_ids": [],
                "punch_closure_receipt_ids": [],
                "independence": "adversarial fixture",
            },
        }
        canonical = json.dumps(core, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
        digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
        event_id = f"20000101T000000Z-OPS-CONTROL-PLANE-referee-{digest[:12]}"
        event = dict(core, id=event_id, content_sha256=digest)
        event_path = repo / "program/events" / f"{event_id}.json"
        event_path.write_text(
            json.dumps(event, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        return event_path

    def record_control_plane_referee(self, repo: Path, sid: str, report: str):
        return run(
            repo,
            "./foundationctl", "record-referee",
            "--packet", "OPS-CONTROL-PLANE", "--session", sid,
            "--review-kind", "software", "--verdict", "PASS",
            "--report", report, "--summary", "committed report identity test",
        )

    def test_rendered_handoff_requires_view_leases_and_stays_current(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            repo = self.clone_fixture(Path(tmp_text), "rendered-handoff")
            status_path = repo / "generated/program_status.md"
            graph_path = repo / "generated/program_graph.json"
            lm_status_path = repo / "generated/living_mind_status.md"
            lm_inventory_path = repo / "generated/living_mind_inventory.json"
            original_status = status_path.read_text(encoding="utf-8")
            original_graph = graph_path.read_text(encoding="utf-8")
            original_lm_status = lm_status_path.read_text(encoding="utf-8")
            original_lm_inventory = lm_inventory_path.read_text(encoding="utf-8")
            initial_event_count = len(list((repo / "program/events").glob("*.json")))

            partial_start = run(
                repo,
                "./foundationctl", "session-start",
                "--actor", "codex-sol", "--provider", "other",
                "--packet", "OPS-CONTROL-PLANE", "--role", "builder",
                "--mode", "write",
                "--path", "foundationctl",
                "--path", "generated/program_status.md",
                "--path", "generated/program_graph.json",
                "--path", "generated/living_mind_status.md",
                expect=0,
            )
            partial_session = partial_start.stdout.splitlines()[0]
            blocked = run(
                repo,
                "./foundationctl", "handoff",
                "--session", partial_session, "--status", "complete",
                "--summary", "missing Living Mind inventory lease must fail closed",
                "--render-generated",
            )
            self.assertEqual(blocked.returncode, 2)
            self.assertIn("generated/living_mind_inventory.json", blocked.stderr)
            self.assertEqual(
                len(list((repo / "program/events").glob("*.json"))),
                initial_event_count,
            )
            self.assertEqual(status_path.read_text(encoding="utf-8"), original_status)
            self.assertEqual(graph_path.read_text(encoding="utf-8"), original_graph)
            self.assertEqual(lm_status_path.read_text(encoding="utf-8"), original_lm_status)
            self.assertEqual(lm_inventory_path.read_text(encoding="utf-8"), original_lm_inventory)
            active = json.loads(
                run(repo, "./foundationctl", "sessions", "--json", expect=0).stdout
            )
            self.assertIn(partial_session, {item["id"] for item in active})

            ordinary = run(
                repo,
                "./foundationctl", "handoff",
                "--session", partial_session, "--status", "paused",
                "--summary", "default handoff remains non-rendering",
                expect=0,
            )
            self.assertEqual(status_path.read_text(encoding="utf-8"), original_status)
            self.assertEqual(graph_path.read_text(encoding="utf-8"), original_graph)
            self.assertEqual(lm_status_path.read_text(encoding="utf-8"), original_lm_status)
            self.assertEqual(lm_inventory_path.read_text(encoding="utf-8"), original_lm_inventory)
            ordinary_event = ordinary.stdout.strip()
            run(repo, "git", "add", ordinary_event, expect=0)
            run(repo, "git", "commit", "-m", "fixture: ordinary handoff", expect=0)

            rendered_start = run(
                repo,
                "./foundationctl", "session-start",
                "--actor", "codex-sol", "--provider", "other",
                "--packet", "OPS-CONTROL-PLANE", "--role", "builder",
                "--mode", "write",
                "--path", "generated/program_status.md",
                "--path", "generated/program_graph.json",
                "--path", "generated/living_mind_status.md",
                "--path", "generated/living_mind_inventory.json",
                expect=0,
            )
            rendered_session = rendered_start.stdout.splitlines()[0]
            rendered = run(
                repo,
                "./foundationctl", "handoff",
                "--session", rendered_session, "--status", "complete",
                "--summary", "render views through the handoff event",
                "--render-generated",
                expect=0,
            )
            rendered_event = rendered.stdout.strip()
            expected_event_count = initial_event_count + 2
            graph = json.loads(graph_path.read_text(encoding="utf-8"))
            self.assertEqual(graph["event_count"], expected_event_count)
            self.assertIn(
                f"- Durable events: **{expected_event_count}**",
                status_path.read_text(encoding="utf-8"),
            )
            run(repo, "./foundationctl", "render", "--check", expect=0)
            self.assertEqual(
                lm_status_path.read_text(encoding="utf-8"),
                original_lm_status,
            )
            # A new durable event is a real formal-frontier authority input.
            # The Living Mind inventory must therefore advance; only generated
            # or test-only commits are projection-neutral.
            self.assertNotEqual(
                lm_inventory_path.read_text(encoding="utf-8"),
                original_lm_inventory,
            )
            active = json.loads(
                run(repo, "./foundationctl", "sessions", "--json", expect=0).stdout
            )
            self.assertNotIn(rendered_session, {item["id"] for item in active})
            changed_paths = {
                line[3:]
                for line in run(repo, "git", "status", "--porcelain", expect=0).stdout.splitlines()
            }
            self.assertEqual(
                changed_paths,
                {
                    rendered_event,
                    "generated/program_status.md",
                    "generated/program_graph.json",
                    "generated/living_mind_inventory.json",
                },
            )

    def test_review_bound_transition_atomically_rotates_semantic_generations(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            repo = self.clone_fixture(Path(tmp_text), "atomic-artifact-rotation")
            packet_path = repo / "program/packets/LM-SEMANTIC-EAR-MOUTH.json"
            v14_receipts = {
                "20260711T221147Z-LM-SEMANTIC-EAR-MOUTH-artifact-56b3d97de614",
                "20260711T221152Z-LM-SEMANTIC-EAR-MOUTH-artifact-d1116e7a75f8",
            }
            v15_receipts = [
                "20260713T151844Z-LM-SEMANTIC-EAR-MOUTH-artifact-5120eaed64f3",
                "20260713T154234Z-LM-SEMANTIC-EAR-MOUTH-artifact-e62e782b7766",
                "20260713T163001Z-LM-SEMANTIC-EAR-MOUTH-artifact-60fb2eae0f57",
                "20260713T170214Z-LM-SEMANTIC-EAR-MOUTH-artifact-46c6d249ee0e",
            ]
            packet = json.loads(packet_path.read_text(encoding="utf-8"))
            self.assertEqual(packet["stage"], "referee_blocked")

            author = run(
                repo,
                "./foundationctl", "session-start",
                "--actor", "codex-ear-mouth-author", "--provider", "other",
                "--packet", "LM-SEMANTIC-EAR-MOUTH", "--role", "author",
                "--mode", "write",
                "--path", "program/packets/LM-SEMANTIC-EAR-MOUTH.json",
                expect=0,
            )
            author_sid = author.stdout.splitlines()[0]
            reopened = run(
                repo,
                "./foundationctl", "transition",
                "--packet", "LM-SEMANTIC-EAR-MOUTH", "--to", "proposed",
                "--session", author_sid,
                "--reason", "test-only lifecycle reopen; no scientific reauthorization",
                expect=0,
            )
            reopened_event_path = reopened.stdout.split("event=", 1)[1].strip()
            author_handoff = run(
                repo,
                "./foundationctl", "handoff",
                "--session", author_sid, "--status", "complete",
                "--summary", "test-only lifecycle reopen; no scientific reauthorization",
                expect=0,
            ).stdout.strip()
            run(
                repo, "git", "add", reopened_event_path, author_handoff,
                str(packet_path.relative_to(repo)), expect=0,
            )
            run(
                repo, "git", "commit", "-m",
                "test-only lifecycle reopen; no scientific reauthorization",
                expect=0,
            )

            packet = json.loads(packet_path.read_text(encoding="utf-8"))
            before = {
                item["receipt_event_id"]: item["status"]
                for item in packet["artifacts"]
                if item.get("receipt_event_id") in v14_receipts | set(v15_receipts)
            }
            self.assertEqual(packet["stage"], "proposed")
            self.assertTrue(all(before[item] == "frozen" for item in v14_receipts))
            self.assertTrue(all(before[item] == "present" for item in v15_receipts))

            report = (
                "docs/referee_transcripts/"
                "SEMANTIC_EAR_MOUTH_TEST_ONLY_V1_5_ATOMIC_ROTATION.md"
            )
            report_path = repo / report
            report_path.write_text(
                "# Test-only v1.5 atomic rotation report\n\n"
                "TEST-ONLY PROVENANCE: synthetic integration fixture; no scientific "
                "review or reauthorization.\n\n"
                "This fixture binds exactly these four v1.5 artifact receipt IDs:\n"
                + "".join(f"- `{receipt_id}`\n" for receipt_id in v15_receipts),
                encoding="utf-8",
            )
            run(repo, "git", "add", report, expect=0)
            run(repo, "git", "commit", "-m", "add synthetic test-only review", expect=0)
            start = run(
                repo,
                "./foundationctl", "session-start",
                "--actor", "fresh-ear-mouth-referee", "--provider", "other",
                "--packet", "LM-SEMANTIC-EAR-MOUTH", "--role", "referee",
                "--mode", "write", "--path", report,
                "--path", "program/packets/LM-SEMANTIC-EAR-MOUTH.json",
                expect=0,
            )
            sid = start.stdout.splitlines()[0]
            recorded = run(
                repo,
                "./foundationctl", "record-referee",
                "--packet", "LM-SEMANTIC-EAR-MOUTH", "--session", sid,
                "--review-kind", "prereg", "--verdict", "PASS",
                "--report", report, "--summary", "atomic v1.5 rotation fixture",
                "--artifact-receipt", v15_receipts[0],
                "--artifact-receipt", v15_receipts[1],
                "--artifact-receipt", v15_receipts[2],
                "--artifact-receipt", v15_receipts[3],
                expect=0,
            )
            review_event_path = recorded.stdout.strip()
            transitioned = run(
                repo,
                "./foundationctl", "transition",
                "--packet", "LM-SEMANTIC-EAR-MOUTH", "--to", "frozen",
                "--session", sid,
                "--reason", "atomically freeze reviewed v1.5 receipts",
                expect=0,
            )
            transition_event_path = transitioned.stdout.split("event=", 1)[1].strip()
            transition_event = json.loads(
                (repo / transition_event_path).read_text(encoding="utf-8")
            )
            packet = json.loads(packet_path.read_text(encoding="utf-8"))
            after = {
                item["receipt_event_id"]: item["status"]
                for item in packet["artifacts"]
                if item.get("receipt_event_id") in v14_receipts | set(v15_receipts)
            }
            self.assertEqual(packet["stage"], "frozen")
            self.assertTrue(all(after[item] == "superseded" for item in v14_receipts))
            self.assertTrue(all(after[item] == "frozen" for item in v15_receipts))
            self.assertEqual(
                transition_event["payload"]["artifact_receipt_ids"], v15_receipts
            )
            updates = transition_event["payload"]["artifact_status_updates"]
            updates_by_receipt = {item["receipt_event_id"]: item for item in updates}
            self.assertEqual(set(updates_by_receipt), v14_receipts | set(v15_receipts))
            self.assertTrue(all(
                updates_by_receipt[item]["from_status"] == "frozen"
                and updates_by_receipt[item]["to_status"] == "superseded"
                for item in v14_receipts
            ))
            self.assertTrue(all(
                updates_by_receipt[item]["from_status"] == "present"
                and updates_by_receipt[item]["to_status"] == "frozen"
                for item in v15_receipts
            ))

            run(
                repo, "git", "add", review_event_path, transition_event_path,
                str(packet_path.relative_to(repo)), expect=0,
            )
            run(repo, "git", "commit", "-m", "atomic semantic generation rotation", expect=0)
            valid = run(repo, "./foundationctl", "check", "--strict")
            self.assertEqual(valid.returncode, 0, valid.stdout)
            old_freeze = next(
                item for item in packet["history"]
                if item.get("event_id")
                == "20260711T184732Z-LM-SEMANTIC-EAR-MOUTH-transition-e6bcb9f36963"
            )
            self.assertEqual(old_freeze["stage"], "frozen")

            # A status-only packet edit cannot counterfeit a later lifecycle state.
            next(
                item for item in packet["artifacts"]
                if item.get("receipt_event_id") == v15_receipts[0]
            )["status"] = "present"
            packet_path.write_text(json.dumps(packet, indent=2) + "\n", encoding="utf-8")
            status_tamper = run(repo, "./foundationctl", "check", "--strict")
            self.assertEqual(status_tamper.returncode, 1)
            self.assertIn("differs from immutable transition tail", status_tamper.stdout)

    def test_review_bound_transition_rejects_stale_review_without_rotation(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            repo = self.clone_fixture(Path(tmp_text), "stale-artifact-rotation")
            packet_path = repo / "program/packets/OPS-CONTROL-PLANE.json"
            before = packet_path.read_bytes()
            report = "docs/referee_transcripts/CONTROL_PLANE_REFEREE_2026-07-11.md"
            sid = self.start_control_plane_referee(repo, report)
            recorded = self.record_control_plane_referee(repo, sid, report)
            self.assertEqual(recorded.returncode, 0, recorded.stderr)
            review_event_path = recorded.stdout.strip()
            run(repo, "git", "add", review_event_path, expect=0)
            run(repo, "git", "commit", "-m", "commit review before attempted rotation", expect=0)
            blocked = run(
                repo,
                "./foundationctl", "transition",
                "--packet", "OPS-CONTROL-PLANE", "--to", "ready_to_fire",
                "--session", sid, "--reason", "stale review must not rotate",
            )
            self.assertEqual(blocked.returncode, 2)
            self.assertIn("review is stale", blocked.stderr)
            self.assertEqual(packet_path.read_bytes(), before)

    def test_later_same_actor_pass_does_not_rewrite_prior_fatal_transition(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            repo = self.clone_fixture(Path(tmp_text), "causal-later-review")
            report = "docs/referee_transcripts/SEMANTIC_EAR_MOUTH_PREREG_V1_1_REFEREE_2026-07-11.md"
            packet = json.loads(
                (repo / "program/packets/LM-SEMANTIC-EAR-MOUTH.json").read_text(
                    encoding="utf-8"
                )
            )
            self.assertEqual(packet["stage"], "referee_blocked")
            blocked_transition = json.loads(
                (
                    repo
                    / "program/events"
                    / f"{packet['history'][-1]['event_id']}.json"
                ).read_text(encoding="utf-8")
            )
            fatal_review = json.loads(
                (
                    repo
                    / "program/events"
                    / f"{blocked_transition['payload']['evidence_event_id']}.json"
                ).read_text(encoding="utf-8")
            )
            self.assertEqual(fatal_review["payload"]["verdict"], "FATAL")
            self.assertEqual(fatal_review["actor"], blocked_transition["actor"])
            reviewed_commit = run(repo, "git", "rev-parse", "HEAD", expect=0).stdout.strip()
            core = {
                "schema_version": 1,
                "kind": "referee",
                "packet": "LM-SEMANTIC-EAR-MOUTH",
                "actor": "fresh-ear-mouth-referee",
                # Deliberately false old wall-clock time: Git history, not this
                # field, must keep the event out of the old transition's past.
                "at": "2000-01-01T00:00:00Z",
                "commit": reviewed_commit,
                "branch": "codex/causal-later-review",
                "payload": {
                    "session": "later-backdated-review-fixture",
                    "role": "referee",
                    "review_kind": "prereg",
                    "verdict": "PASS",
                    "report": report,
                    "sha256": hashlib.sha256((repo / report).read_bytes()).hexdigest(),
                    "summary": "later PASS cannot retroactively rewrite a FATAL transition",
                    "reviewed_commit": reviewed_commit,
                    "artifact_receipt_ids": [],
                    "punch_closure_receipt_ids": [],
                    "independence": "adversarial causal-history fixture",
                },
            }
            canonical = json.dumps(core, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
            digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
            event_id = f"20000101T000000Z-LM-SEMANTIC-EAR-MOUTH-referee-{digest[:12]}"
            event = dict(core, id=event_id, content_sha256=digest)
            event_path = repo / "program/events" / f"{event_id}.json"
            event_path.write_text(
                json.dumps(event, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
            run(repo, "git", "add", str(event_path.relative_to(repo)), expect=0)
            run(repo, "git", "commit", "-m", "add later backdated PASS", expect=0)
            valid = run(repo, "./foundationctl", "check", "--strict")
            self.assertEqual(valid.returncode, 0, valid.stdout)

    def test_live_transition_sees_later_committed_backdated_fatal(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            repo = self.clone_fixture(Path(tmp_text), "live-backdated-fatal")
            report = "docs/referee_transcripts/CONTROL_PLANE_REFEREE_2026-07-11.md"
            report_sha = hashlib.sha256((repo / report).read_bytes()).hexdigest()

            def write_review(at: str, stamp: str, verdict: str, reviewed_commit: str) -> Path:
                core = {
                    "schema_version": 1,
                    "kind": "referee",
                    "packet": "OPS-CONTROL-PLANE",
                    "actor": "fresh-control-plane-referee",
                    "at": at,
                    "commit": reviewed_commit,
                    "branch": "codex/live-backdated-fatal",
                    "payload": {
                        "session": f"committed-{verdict.lower()}-fixture",
                        "role": "built_rig_referee",
                        "review_kind": "software",
                        "verdict": verdict,
                        "report": report,
                        "sha256": report_sha,
                        "summary": f"committed {verdict} causal-order fixture",
                        "reviewed_commit": reviewed_commit,
                        "artifact_receipt_ids": [],
                        "punch_closure_receipt_ids": [],
                        "independence": "adversarial live-selection fixture",
                    },
                }
                canonical = json.dumps(core, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
                digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
                event_id = f"{stamp}-OPS-CONTROL-PLANE-referee-{digest[:12]}"
                event = dict(core, id=event_id, content_sha256=digest)
                path = repo / "program/events" / f"{event_id}.json"
                path.write_text(
                    json.dumps(event, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
                    encoding="utf-8",
                )
                return path

            old_candidate = run(repo, "git", "rev-parse", "HEAD", expect=0).stdout.strip()
            old_pass = write_review(
                "2099-01-01T00:00:00Z", "20990101T000000Z", "PASS", old_candidate
            )
            run(repo, "git", "add", str(old_pass.relative_to(repo)), expect=0)
            run(repo, "git", "commit", "-m", "commit old future-dated pass", expect=0)

            later_candidate = run(repo, "git", "rev-parse", "HEAD", expect=0).stdout.strip()
            later_fatal = write_review(
                "2000-01-01T00:00:00Z", "20000101T000000Z", "FATAL", later_candidate
            )
            run(repo, "git", "add", str(later_fatal.relative_to(repo)), expect=0)
            run(repo, "git", "commit", "-m", "commit later backdated fatal", expect=0)

            sid = self.start_control_plane_referee(repo, report)
            blocked = run(
                repo,
                "./foundationctl", "transition",
                "--packet", "OPS-CONTROL-PLANE", "--to", "ready_to_fire",
                "--session", sid, "--reason", "later committed FATAL must dominate",
            )
            self.assertEqual(blocked.returncode, 2)
            self.assertIn("latest applicable review is FATAL", blocked.stderr)

    def test_merged_concurrent_review_frontier_blocks_conservatively(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            repo = self.clone_fixture(Path(tmp_text), "concurrent-review-frontier")
            packet_id = "FND-LEAN-MIND-BRIDGES"
            referee_actor = "fresh-runtime-referee"
            packet_path = repo / f"program/packets/{packet_id}.json"
            history_before = json.loads(packet_path.read_text(encoding="utf-8"))["history"]
            report = "docs/EP_RUNTIME_BRIDGE_REFEREE_V2_2026-07-11.md"
            report_sha = hashlib.sha256((repo / report).read_bytes()).hexdigest()
            receipt = "20260711T152156Z-FND-LEAN-MIND-BRIDGES-artifact-29abb0619e4c"
            base = run(repo, "git", "rev-parse", "HEAD", expect=0).stdout.strip()

            def write_review(
                *, at: str, stamp: str, verdict: str, branch: str
            ) -> Path:
                core = {
                    "schema_version": 1,
                    "kind": "referee",
                    "packet": packet_id,
                    "actor": referee_actor,
                    "at": at,
                    "commit": base,
                    "branch": branch,
                    "payload": {
                        "session": f"concurrent-{verdict.lower()}-fixture",
                        "role": "referee",
                        "review_kind": "design",
                        "verdict": verdict,
                        "report": report,
                        "sha256": report_sha,
                        "summary": f"concurrent {verdict} frontier fixture",
                        "reviewed_commit": base,
                        "artifact_receipt_ids": [receipt],
                        "punch_closure_receipt_ids": [],
                        "independence": "adversarial concurrent-merge fixture",
                    },
                }
                canonical = json.dumps(core, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
                digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
                event_id = f"{stamp}-{packet_id}-referee-{digest[:12]}"
                event = dict(core, id=event_id, content_sha256=digest)
                path = repo / "program/events" / f"{event_id}.json"
                path.write_text(
                    json.dumps(event, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
                    encoding="utf-8",
                )
                return path

            pass_branch = "fixture/concurrent-pass"
            fatal_branch = "fixture/concurrent-fatal"
            run(repo, "git", "switch", "-c", pass_branch, base, expect=0)
            pass_event = write_review(
                at="2099-01-01T00:00:00Z",
                stamp="20990101T000000Z",
                verdict="PASS",
                branch=pass_branch,
            )
            run(repo, "git", "add", str(pass_event.relative_to(repo)), expect=0)
            run(repo, "git", "commit", "-m", "add concurrent future-dated PASS", expect=0)

            run(repo, "git", "switch", "-c", fatal_branch, base, expect=0)
            fatal_event = write_review(
                at="2000-01-01T00:00:00Z",
                stamp="20000101T000000Z",
                verdict="FATAL",
                branch=fatal_branch,
            )
            run(repo, "git", "add", str(fatal_event.relative_to(repo)), expect=0)
            run(repo, "git", "commit", "-m", "add concurrent backdated FATAL", expect=0)

            run(repo, "git", "switch", pass_branch, expect=0)
            run(
                repo, "git", "merge", "--no-ff", fatal_branch,
                "-m", "merge concurrent review frontier", expect=0,
            )
            valid = run(repo, "./foundationctl", "check", "--strict")
            self.assertEqual(valid.returncode, 0, valid.stdout)
            self.assertEqual(
                json.loads(packet_path.read_text(encoding="utf-8"))["history"],
                history_before,
            )

            start = run(
                repo,
                "./foundationctl", "session-start",
                "--actor", referee_actor, "--provider", "other",
                "--packet", packet_id, "--role", "referee",
                "--mode", "write", "--path", report,
                "--path", f"program/packets/{packet_id}.json",
                expect=0,
            )
            sid = start.stdout.splitlines()[0]
            blocked = run(
                repo,
                "./foundationctl", "transition",
                "--packet", packet_id, "--to", "frozen",
                "--session", sid, "--reason", "concurrent FATAL must dominate PASS",
            )
            self.assertEqual(blocked.returncode, 2)
            self.assertIn("latest applicable review is FATAL", blocked.stderr)

    def test_referee_report_must_be_exactly_committed_at_head(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            tmp = Path(tmp_text)

            untracked = self.clone_fixture(tmp, "untracked-referee-report")
            untracked_report = "docs/referee_transcripts/CONTROL_PLANE_UNTRACKED_REPORT.md"
            sid = self.start_control_plane_referee(untracked, untracked_report)
            (untracked / untracked_report).write_text("# Untracked review\n", encoding="utf-8")
            blocked = self.record_control_plane_referee(untracked, sid, untracked_report)
            self.assertEqual(blocked.returncode, 2)
            self.assertIn("evidence path is not a file in commit", blocked.stderr)

            dirty = self.clone_fixture(tmp, "dirty-referee-report")
            dirty_report = "docs/referee_transcripts/CONTROL_PLANE_REFEREE_2026-07-11.md"
            sid = self.start_control_plane_referee(dirty, dirty_report)
            report_path = dirty / dirty_report
            report_path.write_text(
                report_path.read_text(encoding="utf-8") + "\npost-commit mutation\n",
                encoding="utf-8",
            )
            blocked = self.record_control_plane_referee(dirty, sid, dirty_report)
            self.assertEqual(blocked.returncode, 2)
            self.assertIn("evidence bytes differ from commit", blocked.stderr)

            committed = self.clone_fixture(tmp, "committed-referee-report")
            committed_report = "docs/referee_transcripts/CONTROL_PLANE_COMMITTED_REPORT.md"
            (committed / committed_report).write_text("# Committed review\n\nPASS.\n", encoding="utf-8")
            run(committed, "git", "add", committed_report, expect=0)
            run(committed, "git", "commit", "-m", "add exact referee report", expect=0)
            sid = self.start_control_plane_referee(committed, committed_report)
            accepted = self.record_control_plane_referee(committed, sid, committed_report)
            self.assertEqual(accepted.returncode, 0, accepted.stderr)
            event_path = committed / accepted.stdout.strip()
            event = json.loads(event_path.read_text(encoding="utf-8"))
            self.assertEqual(event["commit"], run(committed, "git", "rev-parse", "HEAD", expect=0).stdout.strip())
            self.assertEqual(event["payload"]["reviewed_commit"], event["commit"])
            self.assertEqual(
                event["payload"]["sha256"],
                hashlib.sha256((committed / committed_report).read_bytes()).hexdigest(),
            )
            valid = run(committed, "./foundationctl", "check", "--strict")
            self.assertEqual(valid.returncode, 0, valid.stdout)
            os.chmod(committed / committed_report, 0o755)
            mode_drift = run(
                committed,
                "./foundationctl", "transition",
                "--packet", "OPS-CONTROL-PLANE", "--to", "ready_to_fire",
                "--session", sid, "--reason", "report mode drift must fail",
            )
            self.assertEqual(mode_drift.returncode, 2)
            self.assertIn("candidate changed after referee evidence", mode_drift.stderr)
            self.assertIn(committed_report, mode_drift.stderr)
            os.chmod(committed / committed_report, 0o644)
            (committed / committed_report).write_text(
                "# Mutated after receipt\n",
                encoding="utf-8",
            )
            invalid = run(committed, "./foundationctl", "check", "--strict")
            self.assertEqual(invalid.returncode, 1)
            self.assertIn(f"SHA-256 mismatch for {committed_report}", invalid.stdout)

    def test_strict_referee_event_requires_exact_reviewed_commit_blob(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            tmp = Path(tmp_text)

            absent = self.clone_fixture(tmp, "forged-absent-referee-report")
            absent_report = "docs/referee_transcripts/CONTROL_PLANE_FORGED_ABSENT_REPORT.md"
            (absent / absent_report).write_text("# Never committed\n", encoding="utf-8")
            absent_head = run(absent, "git", "rev-parse", "HEAD", expect=0).stdout.strip()
            self.write_forged_referee_event(
                absent,
                absent_report,
                hashlib.sha256((absent / absent_report).read_bytes()).hexdigest(),
                absent_head,
            )
            rejected = run(absent, "./foundationctl", "check", "--strict")
            self.assertEqual(rejected.returncode, 1)
            self.assertIn("referee report is absent from reviewed commit", rejected.stdout)

            mismatched = self.clone_fixture(tmp, "forged-mismatched-referee-report")
            mismatched_report = "docs/referee_transcripts/CONTROL_PLANE_FORGED_DIRTY_REPORT.md"
            report_path = mismatched / mismatched_report
            report_path.write_text("# Committed bytes\n", encoding="utf-8")
            run(mismatched, "git", "add", mismatched_report, expect=0)
            run(mismatched, "git", "commit", "-m", "commit referee fixture", expect=0)
            mismatched_head = run(
                mismatched, "git", "rev-parse", "HEAD", expect=0
            ).stdout.strip()
            report_path.write_text("# Dirty replacement bytes\n", encoding="utf-8")
            self.write_forged_referee_event(
                mismatched,
                mismatched_report,
                hashlib.sha256(report_path.read_bytes()).hexdigest(),
                mismatched_head,
            )
            rejected = run(mismatched, "./foundationctl", "check", "--strict")
            self.assertEqual(rejected.returncode, 1)
            self.assertIn(
                "referee report SHA-256 does not identify bytes in reviewed commit",
                rejected.stdout,
            )

    def test_second_round_bypasses_fail_closed(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            tmp = Path(tmp_text)

            latest = self.clone_fixture(tmp, "latest-fatal")
            start = run(
                latest,
                "./foundationctl", "session-start",
                "--actor", "fresh-control-plane-referee", "--provider", "other",
                "--packet", "OPS-CONTROL-PLANE", "--role", "built_rig_referee",
                "--mode", "write",
                "--path", "docs/referee_transcripts/CONTROL_PLANE_REFEREE_2026-07-11.md",
                "--path", "program/packets/OPS-CONTROL-PLANE.json",
                expect=0,
            )
            sid = start.stdout.splitlines()[0]
            for verdict in ("PASS", "FATAL"):
                run(
                    latest,
                    "./foundationctl", "record-referee",
                    "--packet", "OPS-CONTROL-PLANE", "--session", sid,
                    "--review-kind", "software", "--verdict", verdict,
                    "--report", "docs/referee_transcripts/CONTROL_PLANE_REFEREE_2026-07-11.md",
                    "--summary", verdict.lower(),
                    expect=0,
                )
            blocked = run(
                latest,
                "./foundationctl", "transition",
                "--packet", "OPS-CONTROL-PLANE", "--to", "ready_to_fire",
                "--session", sid, "--reason", "older PASS must not win",
            )
            self.assertEqual(blocked.returncode, 2)
            self.assertIn("latest applicable review is FATAL", blocked.stderr)

            stale = self.clone_fixture(tmp, "stale-review")
            start = run(
                stale,
                "./foundationctl", "session-start",
                "--actor", "fresh-control-plane-referee", "--provider", "other",
                "--packet", "OPS-CONTROL-PLANE", "--role", "built_rig_referee",
                "--mode", "write", "--path", "foundationctl",
                "--path", "docs/referee_transcripts/CONTROL_PLANE_REFEREE_2026-07-11.md",
                "--path", "program/packets/OPS-CONTROL-PLANE.json",
                expect=0,
            )
            sid = start.stdout.splitlines()[0]
            run(
                stale,
                "./foundationctl", "record-referee",
                "--packet", "OPS-CONTROL-PLANE", "--session", sid,
                "--review-kind", "software", "--verdict", "PASS",
                "--report", "docs/referee_transcripts/CONTROL_PLANE_REFEREE_2026-07-11.md",
                "--summary", "pass before candidate change",
                expect=0,
            )
            ctl = stale / "foundationctl"
            ctl.write_text(ctl.read_text(encoding="utf-8") + "\n# reviewed-tree mutation\n", encoding="utf-8")
            run(stale, "git", "add", "foundationctl", expect=0)
            run(stale, "git", "commit", "-m", "change reviewed candidate", expect=0)
            blocked = run(
                stale,
                "./foundationctl", "transition",
                "--packet", "OPS-CONTROL-PLANE", "--to", "ready_to_fire",
                "--session", sid, "--reason", "stale review must not promote",
            )
            self.assertNotEqual(blocked.returncode, 0)
            self.assertIn("review is stale", blocked.stderr)

            lease = self.clone_fixture(tmp, "lease-diff")
            start = run(
                lease,
                "./foundationctl", "session-start",
                "--actor", "codex-sol", "--provider", "other",
                "--packet", "OPS-CONTROL-PLANE", "--role", "builder",
                "--mode", "write", "--path", "program",
                expect=0,
            )
            sid = start.stdout.splitlines()[0]
            ctl = lease / "foundationctl"
            ctl.write_text(ctl.read_text(encoding="utf-8") + "\n# out-of-lease mutation\n", encoding="utf-8")
            run(lease, "git", "add", "foundationctl", expect=0)
            run(lease, "git", "commit", "-m", "out of lease", expect=0)
            blocked = run(
                lease,
                "./foundationctl", "handoff", "--session", sid,
                "--status", "complete", "--summary", "must reject",
            )
            self.assertNotEqual(blocked.returncode, 0)
            self.assertIn("outside its lease", blocked.stderr)

            legacy = self.clone_fixture(tmp, "legacy-backdate")
            source = json.loads(
                (legacy / "program/packets/XFER-TEACHER-SCOUT.json").read_text(encoding="utf-8")
            )
            source["id"] = "XFER-BACKDATED-BYPASS"
            source["history"] = [{
                "stage": "scout",
                "at": "2000-01-01T00:00:00Z",
                "actor": "intruder",
                "reason": "backdated post-cutover insertion",
                "legacy_import": True,
            }]
            target = legacy / "program/packets/XFER-BACKDATED-BYPASS.json"
            target.write_text(json.dumps(source, indent=2) + "\n", encoding="utf-8")
            run(legacy, "git", "add", str(target.relative_to(legacy)), expect=0)
            run(legacy, "git", "commit", "-m", "backdated packet", expect=0)
            blocked = run(legacy, "./foundationctl", "check", "--strict")
            self.assertEqual(blocked.returncode, 1)
            self.assertIn("not in the exact legacy allowlist", blocked.stdout)

            freeze = self.clone_fixture(tmp, "artifact-freeze")
            start = run(
                freeze,
                "./foundationctl", "session-start",
                "--actor", "fresh-runtime-referee", "--provider", "other",
                "--packet", "FND-LEAN-MIND-BRIDGES", "--role", "referee",
                "--mode", "write", "--path", "Foundation/Meta.lean",
                "--path", "program/packets/FND-LEAN-MIND-BRIDGES.json",
                expect=0,
            )
            sid = start.stdout.splitlines()[0]
            run(
                freeze,
                "./foundationctl", "record-referee",
                "--packet", "FND-LEAN-MIND-BRIDGES", "--session", sid,
                "--review-kind", "design", "--verdict", "PASS",
                "--report", "Foundation/Meta.lean", "--summary", "artifact-free pass",
                expect=0,
            )
            blocked = run(
                freeze,
                "./foundationctl", "transition",
                "--packet", "FND-LEAN-MIND-BRIDGES", "--to", "frozen",
                "--session", sid, "--reason", "must have frozen artifact",
            )
            self.assertEqual(blocked.returncode, 2)
            self.assertIn("requires at least 1 matching hashed artifact", blocked.stderr)

            deleted = self.clone_fixture(tmp, "event-deletion")
            event = next((deleted / "program/events").glob("*.json"))
            event.unlink()
            run(deleted, "git", "add", "-A", expect=0)
            run(deleted, "git", "commit", "-m", "delete durable event", expect=0)
            blocked = run(deleted, "./foundationctl", "check", "--strict")
            self.assertEqual(blocked.returncode, 1)
            self.assertIn("append-only event ledger is missing", blocked.stdout)

            prereq = self.clone_fixture(tmp, "typed-prerequisite")
            prereq_packet_path = prereq / "program/packets/XFER-TEACHER-SCOUT.json"
            prereq_packet = json.loads(prereq_packet_path.read_text(encoding="utf-8"))
            prereq_packet["prerequisites"] = [{
                "packet": "OPS-CONTROL-PLANE",
                "acceptable_stages": ["complete"],
            }]
            prereq_packet_path.write_text(json.dumps(prereq_packet, indent=2) + "\n", encoding="utf-8")
            run(prereq, "git", "add", str(prereq_packet_path.relative_to(prereq)), expect=0)
            run(prereq, "git", "commit", "-m", "construct unmet prerequisite", expect=0)
            blocked = run(
                prereq,
                "./foundationctl", "transition",
                "--packet", "XFER-TEACHER-SCOUT", "--to", "proposed",
                "--session", "not-used", "--reason", "dependency is still building",
            )
            self.assertEqual(blocked.returncode, 2)
            self.assertIn("blocked by typed prerequisites", blocked.stderr)

    def test_third_round_candidate_and_transaction_edges_fail_closed(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            tmp = Path(tmp_text)

            backdated = self.clone_fixture(tmp, "sessionless-backdate")
            core = {
                "schema_version": 1,
                "kind": "decision",
                "packet": "OPS-CONTROL-PLANE",
                "actor": "codex-sol",
                "at": "2000-01-01T00:00:00Z",
                "commit": run(backdated, "git", "rev-parse", "HEAD", expect=0).stdout.strip(),
                "branch": "codex/sessionless-backdate",
                "payload": {"role": "builder", "decision": "sessionless backdate"},
            }
            canonical = json.dumps(core, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
            digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
            event_id = f"20000101T000000Z-OPS-CONTROL-PLANE-decision-{digest[:12]}"
            event = dict(core, id=event_id, content_sha256=digest)
            event_path = backdated / "program/events" / f"{event_id}.json"
            event_path.write_text(
                json.dumps(event, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
            run(backdated, "git", "add", str(event_path.relative_to(backdated)), expect=0)
            run(backdated, "git", "commit", "-m", "sessionless backdated event", expect=0)
            blocked = run(backdated, "./foundationctl", "check", "--strict")
            self.assertEqual(blocked.returncode, 1)
            self.assertIn("every non-legacy event requires a bound session", blocked.stdout)

            dirty_review = self.clone_fixture(tmp, "dirty-candidate")
            start = run(
                dirty_review,
                "./foundationctl", "session-start",
                "--actor", "fresh-control-plane-referee", "--provider", "other",
                "--packet", "OPS-CONTROL-PLANE", "--role", "built_rig_referee",
                "--mode", "write", "--path", "foundationctl",
                "--path", "docs/referee_transcripts/CONTROL_PLANE_REFEREE_2026-07-11.md",
                "--path", "program/packets/OPS-CONTROL-PLANE.json",
                expect=0,
            )
            sid = start.stdout.splitlines()[0]
            ctl = dirty_review / "foundationctl"
            ctl.write_text(
                ctl.read_text(encoding="utf-8") + "\n# uncommitted candidate change\n",
                encoding="utf-8",
            )
            blocked = run(
                dirty_review,
                "./foundationctl", "record-referee",
                "--packet", "OPS-CONTROL-PLANE", "--session", sid,
                "--review-kind", "software", "--verdict", "PASS",
                "--report", "docs/referee_transcripts/CONTROL_PLANE_REFEREE_2026-07-11.md",
                "--summary", "must not bind dirty candidate",
            )
            self.assertEqual(blocked.returncode, 2)
            self.assertIn("uncommitted non-event paths", blocked.stderr)

            post_review = self.clone_fixture(tmp, "post-review-drift")
            start = run(
                post_review,
                "./foundationctl", "session-start",
                "--actor", "fresh-control-plane-referee", "--provider", "other",
                "--packet", "OPS-CONTROL-PLANE", "--role", "built_rig_referee",
                "--mode", "write", "--path", "foundationctl",
                "--path", "docs/referee_transcripts/CONTROL_PLANE_REFEREE_2026-07-11.md",
                "--path", "program/packets/OPS-CONTROL-PLANE.json",
                expect=0,
            )
            sid = start.stdout.splitlines()[0]
            run(
                post_review,
                "./foundationctl", "record-referee",
                "--packet", "OPS-CONTROL-PLANE", "--session", sid,
                "--review-kind", "software", "--verdict", "PASS",
                "--report", "docs/referee_transcripts/CONTROL_PLANE_REFEREE_2026-07-11.md",
                "--summary", "clean candidate pass",
                expect=0,
            )
            ctl = post_review / "foundationctl"
            ctl.write_text(
                ctl.read_text(encoding="utf-8") + "\n# drift after review\n",
                encoding="utf-8",
            )
            blocked = run(
                post_review,
                "./foundationctl", "transition",
                "--packet", "OPS-CONTROL-PLANE", "--to", "ready_to_fire",
                "--session", sid, "--reason", "must re-review drift",
            )
            self.assertEqual(blocked.returncode, 2)
            self.assertIn("candidate changed after referee evidence", blocked.stderr)

            dirty_artifact = self.clone_fixture(tmp, "dirty-artifact")
            start = run(
                dirty_artifact,
                "./foundationctl", "session-start",
                "--actor", "codex-sol", "--provider", "other",
                "--packet", "OPS-CONTROL-PLANE", "--role", "builder",
                "--mode", "write", "--path", "foundationctl",
                expect=0,
            )
            sid = start.stdout.splitlines()[0]
            ctl = dirty_artifact / "foundationctl"
            ctl.write_text(ctl.read_text(encoding="utf-8") + "\n# dirty artifact\n", encoding="utf-8")
            blocked = run(
                dirty_artifact,
                "./foundationctl", "record-artifact",
                "--packet", "OPS-CONTROL-PLANE", "--session", sid,
                "--kind", "control-source", "--path", "foundationctl",
            )
            self.assertEqual(blocked.returncode, 2)
            self.assertIn("commit the exact artifact first", blocked.stderr)
            packet_path = dirty_artifact / "program/packets/OPS-CONTROL-PLANE.json"
            packet = json.loads(packet_path.read_text(encoding="utf-8"))
            cli_artifact = next(item for item in packet["artifacts"] if item["kind"] == "cli")
            dirty_bytes = ctl.read_bytes()
            cli_artifact.update(
                {
                    "status": "verified",
                    "sha256": hashlib.sha256(dirty_bytes).hexdigest(),
                    "bytes": len(dirty_bytes),
                    "commit": run(dirty_artifact, "git", "rev-parse", "HEAD", expect=0).stdout.strip(),
                }
            )
            packet_path.write_text(json.dumps(packet, indent=2) + "\n", encoding="utf-8")
            blocked = run(dirty_artifact, "./foundationctl", "check", "--strict")
            self.assertEqual(blocked.returncode, 1)
            self.assertIn("does not identify bytes in named commit", blocked.stdout)

            prospective = self.clone_fixture(tmp, "prospective-validation")
            packet_path = prospective / "program/packets/XFER-TEACHER-SCOUT.json"
            packet = json.loads(packet_path.read_text(encoding="utf-8"))
            packet["roles"]["scout"] = "xfer-scout"
            packet_path.write_text(json.dumps(packet, indent=2) + "\n", encoding="utf-8")
            policy_path = prospective / "program/policy.json"
            policy = json.loads(policy_path.read_text(encoding="utf-8"))
            active_stages = set(policy["active_stages"])
            active_count = sum(
                json.loads(path.read_text(encoding="utf-8"))["stage"] in active_stages
                for path in (prospective / "program/packets").glob("*.json")
            )
            policy["wip_limits"]["active_packets"] = active_count
            policy_path.write_text(json.dumps(policy, indent=2) + "\n", encoding="utf-8")
            run(prospective, "git", "add", str(packet_path.relative_to(prospective)), str(policy_path.relative_to(prospective)), expect=0)
            run(prospective, "git", "commit", "-m", "assign prospective scout", expect=0)
            start = run(
                prospective,
                "./foundationctl", "session-start",
                "--actor", "xfer-scout", "--provider", "other",
                "--packet", "XFER-TEACHER-SCOUT", "--role", "scout",
                "--mode", "write", "--path", "program/packets/XFER-TEACHER-SCOUT.json",
                expect=0,
            )
            sid = start.stdout.splitlines()[0]
            before_events = sorted((prospective / "program/events").glob("*.json"))
            blocked = run(
                prospective,
                "./foundationctl", "transition",
                "--packet", "XFER-TEACHER-SCOUT", "--to", "proposed",
                "--session", sid, "--reason", "would exceed WIP",
            )
            self.assertEqual(blocked.returncode, 2)
            self.assertIn("transition would leave an invalid program", blocked.stderr)
            self.assertEqual(before_events, sorted((prospective / "program/events").glob("*.json")))
            persisted = json.loads(packet_path.read_text(encoding="utf-8"))
            self.assertEqual(persisted["stage"], "scout")

    def test_adversarial_session_lifecycle_freeze_and_import_guards(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            tmp = Path(tmp_text)
            repo = tmp / "repo"
            run(tmp, "git", "clone", "--shared", str(ROOT), str(repo), expect=0)
            shutil.copytree(
                ROOT,
                repo,
                dirs_exist_ok=True,
                ignore=shutil.ignore_patterns(".git", ".lake", "__pycache__", "*.pyc"),
            )
            for cloned in sorted(repo.rglob("*"), reverse=True):
                relative = cloned.relative_to(repo)
                if ".git" in relative.parts or ".lake" in relative.parts:
                    continue
                if cloned.is_file() and not (ROOT / relative).exists():
                    cloned.unlink()
            run(repo, "git", "config", "user.email", "foundation-test@example.invalid", expect=0)
            run(repo, "git", "config", "user.name", "Foundation Test", expect=0)

            packet_path = repo / "program/packets/FND-LEAN-MIND-BRIDGES.json"
            packet = json.loads(packet_path.read_text(encoding="utf-8"))
            author_actor = packet["roles"]["author"]
            builder_actor = packet["roles"]["builder"]
            referee_actor = packet["roles"]["referee"]
            run(repo, "git", "branch", "-M", "codex/integration-a", expect=0)
            run(repo, "./foundationctl", "check", "--strict", expect=0)

            worktree_b = tmp / "worktree-b"
            run(repo, "git", "worktree", "add", "-b", "codex/integration-b", str(worktree_b), "HEAD", expect=0)

            start_a = run(
                repo,
                "./foundationctl", "session-start",
                "--actor", author_actor, "--provider", "other",
                "--packet", "FND-LEAN-MIND-BRIDGES", "--role", "author",
                "--mode", "write", "--path", "program/claims",
                expect=0,
            )
            session_a = start_a.stdout.splitlines()[0]

            same_worktree = run(
                repo,
                "./foundationctl", "session-start",
                "--actor", builder_actor, "--provider", "other",
                "--packet", "FND-LEAN-MIND-BRIDGES", "--role", "builder",
                "--mode", "write", "--path", "Foundation/Rung0_Substrate",
            )
            self.assertEqual(same_worktree.returncode, 2)
            self.assertIn("one writer per worktree", same_worktree.stderr)

            alias = run(
                worktree_b,
                "./foundationctl", "session-start",
                "--actor", builder_actor, "--provider", "other",
                "--packet", "FND-LEAN-MIND-BRIDGES", "--role", "builder",
                "--mode", "write", "--path", "program//claims",
            )
            self.assertEqual(alias.returncode, 2)
            self.assertIn("dot/empty path alias", alias.stderr)

            cross_handoff = run(
                worktree_b,
                "./foundationctl", "handoff", "--session", session_a,
                "--status", "complete", "--summary", "wrong worktree",
            )
            self.assertEqual(cross_handoff.returncode, 2)
            self.assertIn("different worktree", cross_handoff.stderr)

            no_session = run(
                repo,
                "./foundationctl", "transition",
                "--packet", "FND-LEAN-MIND-BRIDGES", "--to", "retired",
                "--reason", "bypass attempt",
            )
            self.assertNotEqual(no_session.returncode, 0)
            self.assertIn("--session", no_session.stderr)

            fnd_referee_start = run(
                worktree_b,
                "./foundationctl", "session-start",
                "--actor", referee_actor, "--provider", "other",
                "--packet", "FND-LEAN-MIND-BRIDGES", "--role", "referee",
                "--mode", "write", "--path", "Foundation/Meta.lean",
                "--path", "program/packets/FND-LEAN-MIND-BRIDGES.json",
                expect=0,
            )
            fnd_referee_session = fnd_referee_start.stdout.splitlines()[0]
            no_current_evidence = run(
                worktree_b,
                "./foundationctl", "transition",
                "--packet", "FND-LEAN-MIND-BRIDGES", "--to", "frozen",
                "--session", fnd_referee_session, "--reason", "no review event",
            )
            self.assertEqual(no_current_evidence.returncode, 2)
            self.assertIn("review is stale", no_current_evidence.stderr)

            fake_commit = run(
                worktree_b,
                "./foundationctl", "record-referee",
                "--packet", "FND-LEAN-MIND-BRIDGES", "--session", fnd_referee_session,
                "--review-kind", "design", "--verdict", "PASS",
                "--report", "Foundation/Meta.lean",
                "--summary", "forged", "--reviewed-commit", "deadbeef",
            )
            self.assertEqual(fake_commit.returncode, 2)
            self.assertIn("does not exist", fake_commit.stderr)

            unassigned = run(
                worktree_b,
                "./foundationctl", "session-start",
                "--actor", "intruder", "--provider", "other",
                "--packet", "LM-SEMANTIC-EAR-MOUTH", "--role", "author",
                "--mode", "write", "--path", "docs/SEMANTIC_EAR_MOUTH_PREREG.md",
            )
            self.assertEqual(unassigned.returncode, 2)
            self.assertIn("assigns role author", unassigned.stderr)
            self.assertIn("not intruder", unassigned.stderr)

            self_import = run(
                repo,
                "./foundationctl", "record-import",
                "--packet", "FND-LEAN-MIND-BRIDGES", "--session", session_a,
                "--source", f"{repo.name}/AGENT.md", "--destination", "AGENT.md",
                "--transformation", "self import attempt",
            )
            self.assertEqual(self_import.returncode, 2)
            self.assertIn("self-import", self_import.stderr)

            semantic_path = repo / "program/packets/LM-SEMANTIC-EAR-MOUTH.json"
            semantic = json.loads(semantic_path.read_text(encoding="utf-8"))
            semantic["roles"]["author"] = "same-agent"
            semantic["roles"]["referee"] = "same-agent"
            semantic_path.write_text(json.dumps(semantic, indent=2) + "\n", encoding="utf-8")
            collision = run(repo, "./foundationctl", "check", "--strict")
            self.assertEqual(collision.returncode, 1)
            self.assertIn("forbidden role collision", collision.stdout)
            run(repo, "git", "restore", str(semantic_path.relative_to(repo)), expect=0)

            event_path = next((repo / "program/events").glob("*.json"))
            event = json.loads(event_path.read_text(encoding="utf-8"))
            event["payload"]["summary"] = "tampered after review"
            event_path.write_text(json.dumps(event, indent=2, sort_keys=True) + "\n", encoding="utf-8")
            event_tamper = run(repo, "./foundationctl", "check", "--strict")
            self.assertEqual(event_tamper.returncode, 1)
            self.assertIn("content-addressed event hash mismatch", event_tamper.stdout)
            run(repo, "git", "restore", str(event_path.relative_to(repo)), expect=0)

            prereg = repo / "docs/N2_STEERING_PREREG_2026-07-10.md"
            prereg.write_text(prereg.read_text(encoding="utf-8") + "\ntamper\n", encoding="utf-8")
            frozen_tamper = run(repo, "./foundationctl", "check", "--strict")
            self.assertEqual(frozen_tamper.returncode, 1)
            self.assertIn("frozen/verified artifact SHA-256 mismatch", frozen_tamper.stdout)

    def test_role_scoped_non_promoting_domain_architect_is_confined_and_revoked(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            repo = self.clone_fixture(Path(tmp_text), "domain-role-scope")
            packet_path = repo / "program/packets/PHY-FLUID-MIGRATION.json"
            policy_path = repo / "program/policy.json"

            outside = run(
                repo,
                "./foundationctl", "session-start",
                "--actor", "codex-ns-domain", "--provider", "other",
                "--packet", "PHY-FLUID-MIGRATION", "--role", "domain_architect",
                "--mode", "write",
                "--path", "docs/FLUID_DYNAMICS_CLAIM_LEDGER_2026-07-17.md",
            )
            self.assertEqual(outside.returncode, 2)
            self.assertIn("outside role 'domain_architect' scope", outside.stderr)

            descendant = run(
                repo,
                "./foundationctl", "session-start",
                "--actor", "codex-ns-domain", "--provider", "other",
                "--packet", "PHY-FLUID-MIGRATION", "--role", "domain_architect",
                "--mode", "write",
                "--path", "docs/FLUID_DYNAMICS_NS_DOMAIN_HANDOFF_2026-07-17.md/sidecar",
            )
            self.assertEqual(descendant.returncode, 2)
            self.assertIn("outside role 'domain_architect' scope", descendant.stderr)
            active_after_denials = json.loads(
                run(repo, "./foundationctl", "sessions", "--json", expect=0).stdout
            )
            self.assertFalse(
                any(item["actor"] == "codex-ns-domain" for item in active_after_denials)
            )

            allowed = run(
                repo,
                "./foundationctl", "session-start",
                "--actor", "codex-ns-domain", "--provider", "other",
                "--packet", "PHY-FLUID-MIGRATION", "--role", "domain_architect",
                "--mode", "write",
                "--path", "docs/FLUID_DYNAMICS_NS_DOMAIN_HANDOFF_2026-07-17.md",
                expect=0,
            )
            session_id = allowed.stdout.splitlines()[0]

            handoff_path = (
                repo / "docs/FLUID_DYNAMICS_NS_DOMAIN_HANDOFF_2026-07-17.md"
            )
            original_handoff = handoff_path.read_bytes()
            handoff_path.unlink()
            handoff_path.mkdir()
            sidecar = (
                handoff_path / "sidecar"
            )
            sidecar.write_text("forbidden descendant\n", encoding="utf-8")
            descendant_mutation = run(
                repo,
                "./foundationctl", "handoff",
                "--session", session_id, "--status", "paused",
                "--summary", "descendant mutation must fail",
            )
            self.assertEqual(descendant_mutation.returncode, 2)
            self.assertIn("changed paths outside its lease", descendant_mutation.stderr)
            shutil.rmtree(sidecar.parent)
            handoff_path.write_bytes(original_handoff)

            promotion = run(
                repo,
                "./foundationctl", "transition",
                "--packet", "PHY-FLUID-MIGRATION", "--to", "frozen",
                "--session", session_id,
                "--reason", "domain architect must not promote",
            )
            self.assertEqual(promotion.returncode, 2)
            self.assertIn("cannot perform this mutation", promotion.stderr)

            handoff_path.write_text("exact-path handoff fixture\n", encoding="utf-8")
            run(repo, "git", "add", str(handoff_path.relative_to(repo)), expect=0)
            run(
                repo, "git", "commit", "-m", "fixture: exact domain handoff",
                expect=0,
            )
            events_before_denials = set((repo / "program/events").glob("*.json"))
            artifact_denied = run(
                repo,
                "./foundationctl", "record-artifact",
                "--packet", "PHY-FLUID-MIGRATION", "--session", session_id,
                "--kind", "forbidden-promotion", "--path", str(handoff_path),
            )
            self.assertEqual(artifact_denied.returncode, 2)
            self.assertIn("cannot perform this mutation", artifact_denied.stderr)
            referee_denied = run(
                repo,
                "./foundationctl", "record-referee",
                "--packet", "PHY-FLUID-MIGRATION", "--session", session_id,
                "--review-kind", "design", "--verdict", "PASS",
                "--report", str(handoff_path), "--summary", "forbidden review",
            )
            self.assertEqual(referee_denied.returncode, 2)
            self.assertIn("cannot perform this mutation", referee_denied.stderr)
            self.assertEqual(
                events_before_denials, set((repo / "program/events").glob("*.json"))
            )

            parent_mine = Path(tmp_text)
            run(parent_mine, "git", "init", expect=0)
            run(parent_mine, "git", "config", "user.email", "foundation-test@example.invalid", expect=0)
            run(parent_mine, "git", "config", "user.name", "Foundation Test", expect=0)
            parent_source = parent_mine / "domain-source.md"
            parent_source.write_text("tracked parent source\n", encoding="utf-8")
            run(parent_mine, "git", "add", "domain-source.md", expect=0)
            run(parent_mine, "git", "commit", "-m", "fixture: parent source", expect=0)
            import_denied = run(
                repo,
                "./foundationctl", "record-import",
                "--packet", "PHY-FLUID-MIGRATION", "--session", session_id,
                "--source", "domain-source.md",
                "--destination", "docs/FLUID_DYNAMICS_NS_DOMAIN_HANDOFF_2026-07-17.md",
                "--transformation", "domain architect import must not promote",
            )
            self.assertEqual(import_denied.returncode, 2)
            self.assertIn("cannot perform this mutation", import_denied.stderr)
            self.assertEqual(
                events_before_denials, set((repo / "program/events").glob("*.json"))
            )
            positive_handoff = run(
                repo,
                "./foundationctl", "handoff",
                "--session", session_id, "--status", "complete",
                "--summary", "exact handoff path accepted",
                expect=0,
            )
            run(repo, "git", "add", positive_handoff.stdout.strip(), expect=0)
            run(
                repo, "git", "commit", "-m", "fixture: domain handoff event",
                expect=0,
            )

            second = run(
                repo,
                "./foundationctl", "session-start",
                "--actor", "codex-ns-domain", "--provider", "other",
                "--packet", "PHY-FLUID-MIGRATION", "--role", "domain_architect",
                "--mode", "write",
                "--path", "docs/FLUID_DYNAMICS_NS_DOMAIN_HANDOFF_2026-07-17.md",
                expect=0,
            )
            session_id = second.stdout.splitlines()[0]

            original_packet = packet_path.read_text(encoding="utf-8")
            packet = json.loads(original_packet)
            packet["write_scope"] = [
                scope
                for scope in packet["write_scope"]
                if not scope.startswith("docs/FLUID_DYNAMICS_")
            ]
            packet_path.write_text(
                json.dumps(packet, indent=2) + "\n", encoding="utf-8"
            )
            globally_revoked = run(
                repo,
                "./foundationctl", "handoff",
                "--session", session_id, "--status", "paused",
                "--summary", "must fail after packet boundary removal",
            )
            self.assertEqual(globally_revoked.returncode, 2)
            self.assertIn("no longer inside packet", globally_revoked.stderr)
            packet_path.write_text(original_packet, encoding="utf-8")

            session_record = (
                repo
                / ".git/foundation-coordination-v1/sessions"
                / f"{session_id}.json"
            )
            session_json = json.loads(session_record.read_text(encoding="utf-8"))
            session_json.pop("role_scope_exact")
            session_record.write_text(
                json.dumps(session_json, indent=2, sort_keys=True) + "\n",
                encoding="utf-8",
            )
            legacy_exact_missing = run(
                repo,
                "./foundationctl", "handoff",
                "--session", session_id, "--status", "paused",
                "--summary", "legacy role-scoped session must fail closed",
            )
            self.assertEqual(legacy_exact_missing.returncode, 2)
            self.assertIn(
                "legacy/prefix session must be restarted",
                legacy_exact_missing.stderr,
            )
            session_json["role_scope_exact"] = True
            session_record.write_text(
                json.dumps(session_json, indent=2, sort_keys=True) + "\n",
                encoding="utf-8",
            )

            packet = json.loads(original_packet)
            packet.pop("role_write_scope")
            packet_path.write_text(
                json.dumps(packet, indent=2) + "\n", encoding="utf-8"
            )
            revoked = run(
                repo,
                "./foundationctl", "handoff",
                "--session", session_id, "--status", "paused",
                "--summary", "must fail after role boundary removal",
            )
            self.assertEqual(revoked.returncode, 2)
            self.assertIn(
                "requires a nonempty role_write_scope", revoked.stderr
            )
            invalid_scope = run(repo, "./foundationctl", "check", "--strict")
            self.assertEqual(invalid_scope.returncode, 1)
            self.assertIn(
                "assigned role 'domain_architect' requires a nonempty role_write_scope",
                invalid_scope.stdout,
            )
            packet_path.write_text(original_packet, encoding="utf-8")

            packet = json.loads(original_packet)
            packet["roles"]["author"] = "codex-ns-domain"
            packet_path.write_text(
                json.dumps(packet, indent=2) + "\n", encoding="utf-8"
            )
            alias_bypass = run(repo, "./foundationctl", "check", "--strict")
            self.assertEqual(alias_bypass.returncode, 1)
            self.assertIn("role-scoped actor 'codex-ns-domain'", alias_bypass.stdout)
            packet_path.write_text(original_packet, encoding="utf-8")

            original_policy = policy_path.read_text(encoding="utf-8")
            policy = json.loads(original_policy)
            policy["transition_roles"]["proposed->frozen"].append(
                "domain_architect"
            )
            policy_path.write_text(
                json.dumps(policy, indent=2) + "\n", encoding="utf-8"
            )
            accidental_promotion = run(
                repo, "./foundationctl", "check", "--strict"
            )
            self.assertEqual(accidental_promotion.returncode, 1)
            self.assertIn(
                "non-promoting roles have lifecycle transition authority",
                accidental_promotion.stdout,
            )
            policy_path.write_text(original_policy, encoding="utf-8")

            close_second = run(
                repo,
                "./foundationctl", "handoff",
                "--session", session_id, "--status", "paused",
                "--summary", "close exact domain session before ordinary author fixture",
                expect=0,
            )
            run(repo, "git", "add", close_second.stdout.strip(), expect=0)
            run(repo, "git", "commit", "-m", "fixture: close second domain session", expect=0)

            author_start = run(
                repo,
                "./foundationctl", "session-start",
                "--actor", "codex-fluid-author", "--provider", "other",
                "--packet", "PHY-FLUID-MIGRATION", "--role", "author",
                "--mode", "write",
                "--path", "docs/FLUID_DYNAMICS_PREFIX_FIXTURE",
                expect=0,
            )
            author_session = author_start.stdout.splitlines()[0]
            ordinary_descendant = repo / "docs/FLUID_DYNAMICS_PREFIX_FIXTURE/child.md"
            ordinary_descendant.parent.mkdir()
            ordinary_descendant.write_text(
                "ordinary prefix descendants remain covered\n",
                encoding="utf-8",
            )
            ordinary_handoff = run(
                repo,
                "./foundationctl", "handoff",
                "--session", author_session, "--status", "paused",
                "--summary", "ordinary prefix descendant accepted",
                expect=0,
            )
            self.assertIn("program/events/", ordinary_handoff.stdout)

    def test_living_mind_mcp_binds_execution_and_submits_journaled_queue_update(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            parent = Path(tmp_text)
            repo = parent / "lm-broker"
            run(parent, "git", "clone", "--shared", str(ROOT), str(repo), expect=0)
            run(repo, "git", "checkout", "-B", "main", expect=0)
            shutil.copy2(ROOT / "foundationctl", repo / "foundationctl")
            shutil.copy2(
                ROOT / "program/living_mind/work_registry.json",
                repo / "program/living_mind/work_registry.json",
            )
            shutil.copy2(
                ROOT / "program/living_mind/work_registry.schema.json",
                repo / "program/living_mind/work_registry.schema.json",
            )
            shutil.copy2(
                ROOT / "program/living_mind/formal_candidates.json",
                repo / "program/living_mind/formal_candidates.json",
            )
            shutil.copy2(
                ROOT / "program/living_mind/formal_candidates.schema.json",
                repo / "program/living_mind/formal_candidates.schema.json",
            )
            shutil.copytree(
                ROOT / "experiments/lm_core/command_center",
                repo / "experiments/lm_core/command_center",
                dirs_exist_ok=True,
            )
            shutil.copytree(
                ROOT / "experiments/lm_core/formalization",
                repo / "experiments/lm_core/formalization",
                dirs_exist_ok=True,
            )
            registry_path = repo / "program/living_mind/work_registry.json"
            fixture_registry = json.loads(registry_path.read_text(encoding="utf-8"))
            fixture_work = next(
                row for row in fixture_registry["work_items"] if row["id"] == "LMWORK-0015"
            )
            fixture_work["queue_state"] = "ready"
            fixture_work["allowed_command_ids"] = sorted({
                *fixture_work["allowed_command_ids"],
                "LM-EXECUTOR-CANARY",
            })
            registry_path.write_text(
                json.dumps(fixture_registry, indent=2) + "\n", encoding="utf-8"
            )
            run(repo, "git", "config", "user.email", "foundation-test@example.invalid", expect=0)
            run(repo, "git", "config", "user.name", "Foundation Test", expect=0)
            run(repo, "git", "add", "foundationctl", "program/living_mind", "experiments/lm_core/command_center", "experiments/lm_core/formalization", expect=0)
            run(
                repo,
                "git",
                "commit",
                "--allow-empty",
                "-m",
                "fixture: command center candidate",
                expect=0,
            )
            run(repo, "./foundationctl", "render", "--living-mind-only", expect=0)
            run(repo, "git", "add", "generated", expect=0)
            run(
                repo,
                "git",
                "commit",
                "--allow-empty",
                "-m",
                "fixture: current living mind views",
                expect=0,
            )
            run(repo, "./foundationctl", "check", "--strict", expect=0)

            registry = json.loads(
                (repo / "program/living_mind/work_registry.json").read_text(encoding="utf-8")
            )
            work_id = "LMWORK-0015"
            work = next(row for row in registry["work_items"] if row["id"] == work_id)
            start_args = [
                "./foundationctl", "session-start",
                "--actor", "codex-sol", "--provider", "openai",
                "--model", "broker-integration-fixture",
                "--packet", "LM-CORE-RIG", "--role", "integrator", "--mode", "write",
                "--allow-main", "--recovery-note",
                "isolated disposable fixture exercises the clean-main launch gate",
            ]
            for path in work["write_scope"]:
                start_args.extend(("--path", path))
            session_id = run(repo, *start_args, expect=0).stdout.splitlines()[0]
            context = json.loads(
                run(repo, "./foundationctl", "lm-context", "--work", work_id, expect=0).stdout
            )
            execution_id = "integration-exec-A"
            mcp_python = os.environ.get("FOUNDATION_MCP_PYTHON")
            if mcp_python:
                git_bin = Path(shutil.which("git") or "").resolve()
                rg_bin = Path(shutil.which("rg") or "").resolve()
                self.assertTrue(git_bin.is_file())
                self.assertTrue(rg_bin.is_file())
                handshake_env = dict(os.environ)
                handshake_env.update({
                    "FOUNDATION_MCP_PYTHON": mcp_python,
                    "FOUNDATION_SESSION_ID": session_id,
                    "FOUNDATION_WORK_ID": work_id,
                    "FOUNDATION_CONTEXT_SHA256": context["context_sha256"],
                    "PARALLAX_EXECUTION_ID": execution_id,
                    "FOUNDATION_ROOT": str(repo.resolve()),
                    "FOUNDATION_MCP_PYTHON_SHA256": sha256_file(
                        Path(mcp_python).resolve()
                    ),
                    "FOUNDATION_MCP_LAUNCHER_SHA256": sha256_file(
                        repo / "experiments/lm_core/command_center/trusted_launcher.py"
                    ),
                    "FOUNDATION_MCP_SERVER_SHA256": sha256_file(
                        repo / "experiments/lm_core/command_center/mcp_server.py"
                    ),
                    "FOUNDATION_CONTROL_SHA256": sha256_file(repo / "foundationctl"),
                    "FOUNDATION_MCP_LOCK_SHA256": sha256_file(
                        repo / "experiments/lm_core/command_center/requirements-mcp.lock"
                    ),
                    "FOUNDATION_GIT_BIN": str(git_bin),
                    "FOUNDATION_GIT_SHA256": sha256_file(git_bin),
                    "FOUNDATION_RG_BIN": str(rg_bin),
                    "FOUNDATION_RG_SHA256": sha256_file(rg_bin),
                    "FOUNDATION_WORKER_MODEL": "broker-integration-fixture",
                    "FOUNDATION_WORKER_EFFORT": "high",
                })
                handshake = subprocess.run(
                    [
                        mcp_python,
                        "experiments/lm_core/command_center/handshake_test.py",
                        "experiments/lm_core/command_center/trusted_launcher.py",
                        "--exercise-broker",
                    ],
                    cwd=repo,
                    env=handshake_env,
                    text=True,
                    capture_output=True,
                    check=False,
                    timeout=240,
                )
                self.assertEqual(
                    handshake.returncode, 0, handshake.stdout + handshake.stderr
                )
                handshake_result = json.loads(handshake.stdout)
                self.assertTrue(handshake_result["instructions_present"])
                self.assertTrue(handshake_result["status_call_passed"])
                self.assertEqual(len(handshake_result["tools"]), 11)
                broker = handshake_result["broker"]
                self.assertEqual(broker["claim"]["execution_id"], execution_id)
                self.assertEqual(
                    broker["intake"]["authority"], "user_supplied_unadjudicated"
                )
                self.assertIs(broker["intake"]["credit"], False)
                self.assertIs(broker["intake"]["action_authorized"], False)
                self.assertIs(broker["intake"]["execution_authorized"], False)
                self.assertEqual(broker["registered_run"]["state"], "pending")
                self.assertIs(broker["registered_run"]["execution_authorized"], False)
                self.assertIs(broker["registered_run"]["credit"], False)
                self.assertIs(broker["registered_run"]["promotion"], False)
                self.assertIs(
                    broker["registered_run"]["trusted_supervisor_required"], True
                )
                self.assertEqual(
                    broker["formal_seal"]["state"], "checker_image_not_installed"
                )
                self.assertIs(broker["formal_seal"]["execution_authorized"], False)
                self.assertIs(broker["formal_seal"]["credit"], False)
                self.assertIs(broker["formal_seal"]["theorem_status_granted"], False)
                self.assertEqual(
                    broker["formal_check"]["state"], "checker_image_not_installed"
                )
                self.assertIs(broker["formal_check"]["receipt_available"], False)
                self.assertIs(broker["formal_check"]["credit"], False)
                self.assertGreaterEqual(broker["search"]["match_count"], 1)
                self.assertEqual(
                    broker["patch"]["targets"], ["LIVING_MIND.md"]
                )
                released = broker["release"]
            else:
                self.skipTest("FOUNDATION_MCP_PYTHON is required for the MCP broker integration")
            self.assertEqual(released["queue_state"], "paused")
            self.assertTrue(released["restart_required"])
            updated_registry = json.loads(
                (repo / "program/living_mind/work_registry.json").read_text(encoding="utf-8")
            )
            updated_work = next(
                row for row in updated_registry["work_items"] if row["id"] == work_id
            )
            self.assertEqual(updated_work["queue_state"], "paused")
            event = json.loads((repo / released["event_path"]).read_text(encoding="utf-8"))
            self.assertEqual(event["payload"]["execution_id"], execution_id)
            self.assertFalse(event["payload"]["credit"])
            intake_registry = json.loads(
                (repo / "program/living_mind/intake.json").read_text(encoding="utf-8")
            )
            intake_record = intake_registry["records"][-1]
            self.assertEqual(intake_record["id"], broker["intake"]["record_id"])
            self.assertEqual(intake_record["recorded_by"]["work_id"], work_id)
            self.assertFalse(intake_record["credit"])


if __name__ == "__main__":
    unittest.main()

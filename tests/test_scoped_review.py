"""Exercise real Git diffs, preflight, fuse, detached review and CAS on disposable repos."""
import contextlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ci"))
import review_gate as gate
import verify_tracks as tracks


class ScopedReview(unittest.TestCase):
    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.repo, text=True,
                                       stderr=subprocess.PIPE).strip()

    def put(self, path, contents):
        dest = self.repo / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(contents, encoding="utf-8")
        return dest

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-m", "fixture")
        return self.git("rev-parse", "HEAD")

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name).resolve() / "repo"
        self.repo.mkdir()
        self.git("init", "-b", "main")
        self.git("config", "user.name", "Review Fixture")
        self.git("config", "user.email", "review@example.invalid")
        for path in ("ci/review_gate.py", "ci/verify_tracks.py", "ci/verify_docs.py"):
            self.put(path, (ROOT / path).read_text())
        policy = json.loads((ROOT / "program/policy.json").read_bytes())
        policy["certification"]["guides"] = ["README.md"]
        self.put("program/policy.json", json.dumps(policy))
        self.put("experiments/lm_core/adapters/u1_body_binding.json",
                 json.dumps({"formal_basis": [{"path": "Foundation/Rung0_Substrate/Kuramoto.lean"}]}))
        self.put("program/packets/OPS-EXAMPLE.json", json.dumps({
            "id": "OPS-EXAMPLE", "stage": "proposed", "work_kind": "operations",
            "roles": {"author": "author", "referee": "reviewer"},
            "write_scope": ["README.md", "docs/referee_transcripts"], "prerequisites": [],
        }))
        # Small stand-ins for the inventory producers. Run the actual guide
        # checker and controller without requiring a math or experiment install.
        self.put("foundationctl", '#!/bin/sh\nexit 0\n').chmod(0o755)
        self.put("experiments/lm_core/reconciliation/formal_map/build_formal_declaration_map.py",
                 'print("fixture inventory")\n')
        self.put("scripts/experiments.py", 'print("fixture experiments")\n')
        self.put("tests/test_research_map.py",
                 "import unittest\nclass Navigation(unittest.TestCase):\n"
                 "    def test_navigation(self):\n        self.assertTrue(True)\n")
        self.put("generated/registry.yaml", "node_count: 1\n    kind: proven\n")
        self.put("README.md", "First guide\n")
        self.base = self.commit()
        self.root = gate.control_root(self.repo)
        self.git("switch", "-c", "candidate")

    def prior(self):
        tree = self.git("rev-parse", "main^{tree}")
        # Seed only a fixture cutover. No live custody paths are used.
        attestation = self.root / "attestations/prior.json"
        attestation.write_bytes(gate.stable_json_bytes({
            "kind": gate.KIND_ATTESTATION, "review_id": "prior", "outcome": "green",
            "cutover_eligible": True, "candidate": {"commit": self.base, "tree": tree},
        }))
        receipt = self.root / "cutovers/prior.json"
        receipt.write_bytes(gate.stable_json_bytes({
            "kind": gate.KIND_CUTOVER, "review_id": "prior", "new_main": self.base,
            "new_tree": tree, "attestation_sha256": gate.sha256_file(attestation),
        }))
        receipt.chmod(0o600)
        attestation.chmod(0o600)
        return receipt

    def args(self, verb, *extra):
        args = ["--repo", str(self.repo), verb]
        if verb != "cutover":
            args.extend(["--packet", "OPS-EXAMPLE", "--candidate", "HEAD",
                         "--expected-main", "main", "--referee-report",
                         "docs/referee_transcripts/EXAMPLE.md"])
        return gate.build_parser().parse_args([*args, *extra])

    def test_docs_review_reuses_base_and_keeps_fuse_log_and_cutover_guards(self):
        self.put("README.md", "[Registry](generated/registry.yaml)\n")
        candidate = self.commit()
        self.assertEqual(gate.certification_plan(self.repo, self.base, candidate,
                                                "OPS-EXAMPLE")["profile"], "full")
        receipt = self.prior()
        with tempfile.TemporaryFile(mode="w+") as output, contextlib.redirect_stdout(output), patch.object(
            gate, "clone_cache", side_effect=AssertionError("cache not required")
        ), patch.object(gate, "resolve_cert_python", side_effect=AssertionError("no runtime")):
            ready = self.args("readiness")
            self.assertEqual(gate.run_readiness(ready), 0)
            run = self.args("run", "--review-id", "doc-check", "--output-root",
                            str(self.repo.parent / "review"))
            self.assertEqual(gate.run_review(run), 0)
            with self.assertRaisesRegex(gate.ReviewGateError, "already consumed"):
                gate.run_review(run)
            report = gate._validate_green_attestation(self.repo, self.root, "doc-check")
            self.assertEqual([row["name"] for row in report["suites"]], ["documentation"])
            self.assertIsNone(report["cache_clone"])
            self.assertFalse((self.repo.parent / "review/hostile").exists())
            before = receipt.read_bytes()
            receipt.unlink()
            with self.assertRaisesRegex(gate.ReviewGateError, "readiness"):
                gate._validate_green_attestation(self.repo, self.root, "doc-check")
            receipt.write_bytes(before)
            receipt.chmod(0o600)
            log = Path(report["suites"][0]["log_path"])
            before = log.read_bytes()
            log.write_bytes(b"changed")
            with self.assertRaisesRegex(gate.ReviewGateError, "suite log"):
                gate._validate_green_attestation(self.repo, self.root, "doc-check")
            log.write_bytes(before)
            self.git("switch", "main")
            cut = self.args("cutover", "--review-id", "doc-check",
                            "--main-worktree", str(self.repo))
            self.assertEqual(gate.cutover_review(cut), 0)
            self.assertEqual(self.git("rev-parse", "main"), candidate)
            with self.assertRaisesRegex(gate.ReviewGateError, "already consumed"):
                gate.cutover_review(cut)

    def test_known_and_unknown_inputs(self):
        for path, expected in [
            ("README.md", "documentation"), ("docs/guides/start.md", "organization"),
            ("scripts/experiments.py", "organization"), ("Foundation/Rung0_Substrate/X.lean", "math"),
            ("experiments/lm_core/organism/model.py", "living-mind"),
            ("ci/review_gate.py", "full"), ("ci/verify_tracks.py", "full"),
            ("program/policy.json", "full"), ("docs/REVIEW_GATE_PROTOCOL.md", "full"),
            ("foundationctl", "full"), ("unknown.md", "full"), ("generated/registry.yaml", "math"),
            ("Foundation/Rung0_Substrate/Kuramoto.lean", "full"),
            ("lake-manifest.json", "full"), ("program/claims/TEST.json", "full"),
        ]:
            with self.subTest(path=path):
                self.put(path, "edited\n")
                self.assertEqual(tracks.integration_profile(self.repo, self.base, self.commit()), expected)
                self.git("reset", "--hard", self.base)

    def test_mixed_change_and_rename_escalate(self):
        self.git("mv", "foundationctl", "README-moved.md")
        self.put("README.md", "new guide")
        self.assertEqual(tracks.integration_profile(self.repo, self.base, self.commit()), "full")
        self.git("reset", "--hard", self.base)
        self.put("README.md", "new guide")
        self.put("Foundation/Rung0_Substrate/Test.lean", "example : True := trivial")
        self.assertEqual(tracks.integration_jobs(self.base, self.repo), ["integration"])
        self.assertEqual(tracks.integration_profile(self.repo, self.base, self.commit()), "full")

    def test_metadata_and_mode_changes(self):
        self.put("README.md", "new guide")
        self.put("program/events/entry.json", json.dumps({"packet":"OPS-EXAMPLE","kind":"handoff"}))
        self.assertEqual(tracks.integration_profile(self.repo, self.base, self.commit(),
                                                   "OPS-EXAMPLE"), "documentation")
        self.assertEqual(tracks.integration_profile(self.repo, self.base, "HEAD", "OTHER"), "full")
        self.git("reset", "--hard", self.base)
        (self.repo / "README.md").unlink()
        (self.repo / "README.md").symlink_to("foundationctl")
        self.assertEqual(tracks.integration_profile(self.repo, self.base, self.commit()), "full")

    def test_invalid_guide_stops_before_fuse(self):
        self.prior()
        for guide in ("[bad](missing.md)", "99 machine-checked proofs", "file://workstation/path"):
            self.put("README.md", guide)
            self.commit()
            with tempfile.TemporaryFile(mode="w+") as output, contextlib.redirect_stdout(output):
                self.assertEqual(gate.run_readiness(self.args("readiness")), 1)
        self.assertFalse(list((self.root / "fuses-by-review").iterdir()))

    def test_ordinary_packet_can_accompany_docs_but_a_permission_change_cannot(self):
        self.put("README.md", "new guide")
        packet = "program/packets/OPS-GUIDE.json"
        self.put(packet, json.dumps({"stage": "proposed", "id": "OPS-GUIDE"}))
        self.put("program/events/created.json", json.dumps({
            "kind": "decision", "packet": "OPS-GUIDE", "payload": {"action": "packet-created"}}))
        self.put("generated/program_status.md", "generated")
        self.commit()
        self.assertEqual(tracks.integration_jobs(self.base, self.repo), ["documentation", "currentness"])
        old = "program/packets/OPS-EXAMPLE.json"
        data = json.loads((self.repo / old).read_bytes())
        data["write_scope"].append("ci")
        self.put(old, json.dumps(data))
        self.commit()
        self.assertEqual(tracks.integration_jobs(self.base, self.repo), ["integration"])

    def test_profiles_do_not_silently_pick_other_tracks(self):
        for name in ("organization", "documentation", "math", "living-mind"):
            policy = gate.required_suites({"certification": {"profile": name, "python": sys.executable}})
            self.assertEqual(policy, ((name, (sys.executable, "-I", "-B", "ci/verify_tracks.py",
                                             "--track", name)),))
            with self.assertRaises(gate.ReviewGateError):
                gate.validate_invocation_census([], policy)
        with self.assertRaises(gate.ReviewGateError):
            gate.required_suites({"certification": {"profile": "unknown"}})

    def test_release_can_only_escalate(self):
        self.prior()
        self.put("README.md", "edited\n")
        tip = self.commit()
        plan, blockers = gate.immutable_readiness_contract(
            self.repo, candidate=tip, candidate_tree=self.git("rev-parse","HEAD^{tree}"),
            expected_main=self.base, packet_id="OPS-EXAMPLE", owner_role="author",
            referee_report="docs/referee_transcripts/EXAMPLE.md", full_review=True)
        self.assertFalse(blockers)
        self.assertEqual(plan["certification"]["profile"], "full")

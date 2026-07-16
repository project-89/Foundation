import json
import hashlib
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def run(cwd: Path, *args: str, expect: int | None = None) -> subprocess.CompletedProcess[str]:
    proc = subprocess.run(args, cwd=cwd, text=True, capture_output=True, check=False)
    if expect is not None and proc.returncode != expect:
        raise AssertionError(
            f"command returned {proc.returncode}, expected {expect}: {args}\nstdout={proc.stdout}\nstderr={proc.stderr}"
        )
    return proc


class ControlPlaneIntegrationTests(unittest.TestCase):
    def clone_fixture(self, parent: Path, name: str) -> Path:
        repo = parent / name
        run(parent, "git", "clone", "--shared", str(ROOT), str(repo), expect=0)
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
        run(repo, "git", "add", "-A", expect=0)
        run(repo, "git", "commit", "--allow-empty", "-m", "second-round fixture", expect=0)
        run(repo, "git", "branch", "-M", f"codex/{name}", expect=0)
        run(repo, "./foundationctl", "check", "--strict", expect=0)
        return repo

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

    def test_review_bound_transition_historically_seals_semantic_generations(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            repo = self.clone_fixture(Path(tmp_text), "atomic-artifact-rotation")
            packet_path = repo / "program/packets/LM-SEMANTIC-EAR-MOUTH.json"
            packet = json.loads(packet_path.read_text(encoding="utf-8"))
            v13_receipts = {
                "20260711T183051Z-LM-SEMANTIC-EAR-MOUTH-artifact-f7a6197880d8",
                "20260711T183052Z-LM-SEMANTIC-EAR-MOUTH-artifact-3dde8c41ea01",
            }
            v14_receipts = [
                "20260711T221147Z-LM-SEMANTIC-EAR-MOUTH-artifact-56b3d97de614",
                "20260711T221152Z-LM-SEMANTIC-EAR-MOUTH-artifact-d1116e7a75f8",
            ]
            before = {
                item["receipt_event_id"]: item["status"]
                for item in packet["artifacts"]
                if item.get("receipt_event_id") in v13_receipts | set(v14_receipts)
            }
            self.assertTrue(all(before[item] == "superseded" for item in v13_receipts))
            self.assertTrue(all(before[item] == "frozen" for item in v14_receipts))
            self.assertEqual(run(repo, "./foundationctl", "check", "--strict").returncode, 0)
            transition_event_path = (
                "program/events/20260712T002227Z-LM-SEMANTIC-EAR-MOUTH-"
                "transition-14904bbb6d6f.json"
            )
            transition_event = json.loads(
                (repo / transition_event_path).read_text(encoding="utf-8")
            )
            self.assertEqual(
                transition_event["payload"]["artifact_receipt_ids"], v14_receipts
            )
            updates = transition_event["payload"]["artifact_status_updates"]
            self.assertEqual(
                {(item["from_status"], item["to_status"]) for item in updates},
                {("frozen", "superseded"), ("present", "frozen")},
            )

            # A status-only packet edit cannot counterfeit a later lifecycle state.
            next(
                item for item in packet["artifacts"]
                if item.get("receipt_event_id") == v14_receipts[0]
            )["status"] = "present"
            packet_path.write_text(json.dumps(packet, indent=2) + "\n", encoding="utf-8")
            status_tamper = run(repo, "./foundationctl", "check", "--strict")
            self.assertEqual(status_tamper.returncode, 1)
            self.assertIn("differs from immutable transition tail", status_tamper.stdout)

    def test_nonreview_launch_requires_and_rotates_exact_manifest_receipts(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            repo = self.clone_fixture(Path(tmp_text), "receipt-bound-launch")
            packet_rel = "program/packets/OPS-CONTROL-PLANE.json"
            packet_path = repo / packet_rel

            # This fixture exercises a second running packet without weakening
            # the repository's production concurrency limit.
            policy_path = repo / "program/policy.json"
            policy = json.loads(policy_path.read_text(encoding="utf-8"))
            policy["wip_limits"]["running_verdicts"] = 2
            policy_path.write_text(json.dumps(policy, indent=2) + "\n", encoding="utf-8")
            run(repo, "git", "add", "program/policy.json", expect=0)
            run(repo, "git", "commit", "-m", "test allow second running packet", expect=0)

            builder_start = run(
                repo,
                "./foundationctl", "session-start",
                "--actor", "codex-sol", "--provider", "other",
                "--packet", "OPS-CONTROL-PLANE", "--role", "builder",
                "--mode", "write", "--path", "foundationctl", "--path", packet_rel,
                expect=0,
            )
            builder_sid = builder_start.stdout.splitlines()[0]
            built_recorded = run(
                repo,
                "./foundationctl", "record-artifact",
                "--packet", "OPS-CONTROL-PLANE", "--session", builder_sid,
                "--kind", "control-release", "--path", "foundationctl",
                expect=0,
            )
            built_event_rel = built_recorded.stdout.strip()
            built_event = json.loads((repo / built_event_rel).read_text(encoding="utf-8"))
            packet = json.loads(packet_path.read_text(encoding="utf-8"))
            packet["artifacts"].append({
                "kind": built_event["payload"]["kind"],
                "path": built_event["payload"]["path"],
                "repo": built_event["payload"]["repo"],
                "status": "present",
                "sha256": built_event["payload"]["sha256"],
                "bytes": built_event["payload"]["bytes"],
                "commit": built_event["commit"],
                "receipt_event_id": built_event["id"],
                "gate_role": "built_candidate",
            })
            packet_path.write_text(json.dumps(packet, indent=2) + "\n", encoding="utf-8")
            run(repo, "git", "add", built_event_rel, packet_rel, expect=0)
            run(repo, "git", "commit", "-m", "register control release fixture", expect=0)
            builder_handoff = run(
                repo,
                "./foundationctl", "handoff", "--session", builder_sid,
                "--status", "complete", "--summary", "release fixture registered",
                expect=0,
            ).stdout.strip()
            run(repo, "git", "add", builder_handoff, expect=0)
            run(repo, "git", "commit", "-m", "close fixture builder", expect=0)

            report = "docs/referee_transcripts/CONTROL_PLANE_FINAL_REFEREE_2026-07-11.md"
            referee_sid = self.start_control_plane_referee(repo, report)
            review_rel = run(
                repo,
                "./foundationctl", "record-referee",
                "--packet", "OPS-CONTROL-PLANE", "--session", referee_sid,
                "--review-kind", "software", "--verdict", "PASS",
                "--report", report, "--summary", "fixture release pass",
                "--artifact-receipt", built_event["id"],
                expect=0,
            ).stdout.strip()
            ready = run(
                repo,
                "./foundationctl", "transition",
                "--packet", "OPS-CONTROL-PLANE", "--to", "ready_to_fire",
                "--session", referee_sid, "--reason", "fixture release reviewed",
                expect=0,
            )
            ready_event_rel = ready.stdout.split("event=", 1)[1].strip()
            referee_handoff = run(
                repo,
                "./foundationctl", "handoff", "--session", referee_sid,
                "--status", "complete", "--summary", "fixture ready to launch",
                expect=0,
            ).stdout.strip()
            run(
                repo, "git", "add", review_rel, ready_event_rel, referee_handoff, packet_rel,
                expect=0,
            )
            run(repo, "git", "commit", "-m", "review fixture release", expect=0)

            executor_start = run(
                repo,
                "./foundationctl", "session-start",
                "--actor", "foundation-ci", "--provider", "other",
                "--packet", "OPS-CONTROL-PLANE", "--role", "executor",
                "--mode", "write", "--path", packet_rel,
                "--path", "program/policy.json", "--path", "program/README.md",
                expect=0,
            )
            executor_sid = executor_start.stdout.splitlines()[0]
            manifest_event_rels = []
            manifest_events = []
            for manifest_path in ("program/policy.json", "program/README.md"):
                recorded = run(
                    repo,
                    "./foundationctl", "record-artifact",
                    "--packet", "OPS-CONTROL-PLANE", "--session", executor_sid,
                    "--kind", "execution-manifest", "--path", manifest_path,
                    expect=0,
                )
                event_rel = recorded.stdout.strip()
                manifest_event_rels.append(event_rel)
                manifest_events.append(
                    json.loads((repo / event_rel).read_text(encoding="utf-8"))
                )
            packet = json.loads(packet_path.read_text(encoding="utf-8"))
            for event in manifest_events:
                packet["artifacts"].append({
                    "kind": event["payload"]["kind"],
                    "path": event["payload"]["path"],
                    "repo": event["payload"]["repo"],
                    "status": "present",
                    "sha256": event["payload"]["sha256"],
                    "bytes": event["payload"]["bytes"],
                    "commit": event["commit"],
                    "receipt_event_id": event["id"],
                    "gate_role": "execution_manifest",
                })
            packet_path.write_text(json.dumps(packet, indent=2) + "\n", encoding="utf-8")
            run(repo, "git", "add", packet_rel, *manifest_event_rels, expect=0)
            run(repo, "git", "commit", "-m", "register exact launch cohort", expect=0)

            missing = run(
                repo,
                "./foundationctl", "transition",
                "--packet", "OPS-CONTROL-PLANE", "--to", "running",
                "--session", executor_sid, "--reason", "missing receipts must fail",
            )
            self.assertEqual(missing.returncode, 2)
            self.assertIn("requires at least one explicit --artifact-receipt", missing.stderr)

            wrong = run(
                repo,
                "./foundationctl", "transition",
                "--packet", "OPS-CONTROL-PLANE", "--to", "running",
                "--session", executor_sid, "--reason", "wrong role must fail",
                "--artifact-receipt", built_event["id"],
            )
            self.assertEqual(wrong.returncode, 2)
            self.assertIn("wrong gate role", wrong.stderr)

            partial = run(
                repo,
                "./foundationctl", "transition",
                "--packet", "OPS-CONTROL-PLANE", "--to", "running",
                "--session", executor_sid, "--reason", "partial cohort must fail",
                "--artifact-receipt", manifest_events[0]["id"],
            )
            self.assertEqual(partial.returncode, 2)
            self.assertIn("causal candidate cohort", partial.stderr)

            launched = run(
                repo,
                "./foundationctl", "transition",
                "--packet", "OPS-CONTROL-PLANE", "--to", "running",
                "--session", executor_sid, "--reason", "consume exact launch cohort",
                "--artifact-receipt", manifest_events[0]["id"],
                "--artifact-receipt", manifest_events[1]["id"],
                expect=0,
            )
            launch_event_rel = launched.stdout.split("event=", 1)[1].strip()
            launch_event = json.loads((repo / launch_event_rel).read_text(encoding="utf-8"))
            self.assertEqual(
                launch_event["payload"]["artifact_receipt_ids"],
                [manifest_events[0]["id"], manifest_events[1]["id"]],
            )
            self.assertEqual(
                {item["to_status"] for item in launch_event["payload"]["artifact_status_updates"]},
                {"verified"},
            )
            packet = json.loads(packet_path.read_text(encoding="utf-8"))
            manifest_statuses = {
                item["receipt_event_id"]: item["status"]
                for item in packet["artifacts"]
                if item.get("receipt_event_id") in {event["id"] for event in manifest_events}
            }
            self.assertEqual(set(manifest_statuses.values()), {"verified"})
            executor_handoff = run(
                repo,
                "./foundationctl", "handoff", "--session", executor_sid,
                "--status", "complete", "--summary", "exact cohort consumed",
                expect=0,
            ).stdout.strip()
            run(
                repo, "git", "add", launch_event_rel, executor_handoff, packet_rel,
                expect=0,
            )
            run(repo, "git", "commit", "-m", "seal receipt-bound launch", expect=0)
            valid = run(repo, "./foundationctl", "check", "--strict")
            self.assertEqual(valid.returncode, 0, valid.stdout)

            launch_event["payload"].pop("artifact_status_updates")
            (repo / launch_event_rel).write_text(
                json.dumps(launch_event, indent=2, sort_keys=True) + "\n", encoding="utf-8"
            )
            tampered = run(repo, "./foundationctl", "check", "--strict")
            self.assertEqual(tampered.returncode, 1)
            self.assertTrue(
                "lacks its immutable artifact receipt/status snapshot" in tampered.stdout
                or "event bytes differ from immutable introduction" in tampered.stdout,
                tampered.stdout,
            )

    def test_review_bound_transition_rejects_stale_review_without_rotation(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            repo = self.clone_fixture(Path(tmp_text), "stale-artifact-rotation")
            packet_path = repo / "program/packets/OPS-CONTROL-PLANE.json"
            before = packet_path.read_bytes()
            report = "docs/referee_transcripts/CONTROL_PLANE_FINAL_REFEREE_2026-07-11.md"
            sid = self.start_control_plane_referee(repo, report)
            recorded = run(
                repo,
                "./foundationctl", "record-referee",
                "--packet", "OPS-CONTROL-PLANE", "--session", sid,
                "--review-kind", "software", "--verdict", "PASS",
                "--report", report, "--summary", "stale rotation fixture",
                expect=0,
            )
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

    def test_later_backdated_review_does_not_rewrite_prior_history(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            repo = self.clone_fixture(Path(tmp_text), "causal-later-review")
            report = "docs/referee_transcripts/SEMANTIC_EAR_MOUTH_PREREG_V1_1_REFEREE_2026-07-11.md"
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
                    "verdict": "FATAL",
                    "report": report,
                    "sha256": hashlib.sha256((repo / report).read_bytes()).hexdigest(),
                    "summary": "later review cannot retroactively rewrite a transition",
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
            run(repo, "git", "commit", "-m", "add later backdated review", expect=0)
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
            policy["wip_limits"]["active_packets"] = 3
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


if __name__ == "__main__":
    unittest.main()

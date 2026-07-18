import json
import hashlib
import datetime as dt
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
        # Foundation is normally nested inside the parent coherence-lattice mine.
        # Reproduce that shape so parent provenance checks have a real Git root.
        if not (parent / ".git").exists():
            run(parent, "git", "init", expect=0)
            run(parent, "git", "config", "user.email", "mine-test@example.invalid", expect=0)
            run(parent, "git", "config", "user.name", "Mine Test", expect=0)
            common_text = run(
                ROOT, "git", "rev-parse", "--git-common-dir", expect=0
            ).stdout.strip()
            common = Path(common_text)
            if not common.is_absolute():
                common = (ROOT / common).resolve()
            source_mine = common.parent.parent
            parent_paths: set[str] = set()
            for records_dir in (ROOT / "program" / "claims", ROOT / "program" / "packets"):
                for record_path in records_dir.glob("*.json"):
                    record = json.loads(record_path.read_text(encoding="utf-8"))
                    for collection in (record.get("evidence", []), record.get("artifacts", [])):
                        for item in collection if isinstance(collection, list) else []:
                            if (
                                isinstance(item, dict)
                                and item.get("repo") == "parent"
                                and isinstance(item.get("path"), str)
                            ):
                                parent_paths.add(item["path"])
            for path_text in sorted(parent_paths):
                source = source_mine / path_text
                destination = parent / path_text
                if source.is_file():
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(source, destination)
                elif source.is_dir():
                    shutil.copytree(source, destination, dirs_exist_ok=True)
            run(parent, "git", "add", "-A", expect=0)
            run(parent, "git", "commit", "--allow-empty", "-m", "mine fixture", expect=0)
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

    @staticmethod
    def packet_create_draft(packet_id: str) -> dict:
        return {
            "$schema": "../schema/packet.schema.json",
            "id": packet_id,
            "title": "Packet-create integration fixture",
            "lane": "living_mind",
            "claim_ids": ["LM-ROUTING-DIRECTIONAL"],
            "stage": "scout",
            "priority": "P3",
            "work_kind": "empirical",
            "objective": "Exercise fail-closed post-cutover packet creation.",
            "success_criteria": ["Packet and initial decision are created together"],
            "prerequisites": [],
            "roles": {
                "orchestrator": "michael",
                "author": "fixture-author",
                "referee": "fixture-referee",
                "builder": "fixture-builder",
                "built_rig_referee": "fixture-built-referee",
                "executor": "fixture-executor",
                "adjudicator": "fixture-adjudicator",
                "integrator": "codex-sol",
            },
            "write_scope": [f"program/packets/{packet_id}.json"],
            "artifacts": [],
            "history": [],
            "next_action": "Fresh author begins only after the bootstrap commit.",
        }

    @staticmethod
    def canonical_sha256(value: object) -> str:
        encoded = json.dumps(
            value, indent=2, sort_keys=True, ensure_ascii=False
        ) + "\n"
        return hashlib.sha256(encoded.encode("utf-8")).hexdigest()

    @classmethod
    def rehash_event(cls, event: dict) -> dict:
        event = dict(event)
        core = {
            key: value
            for key, value in event.items()
            if key not in {"id", "content_sha256"}
        }
        digest = cls.canonical_sha256(core)
        event["content_sha256"] = digest
        event["id"] = "-".join(event["id"].split("-")[:-1]) + f"-{digest[:12]}"
        return event

    def test_packet_create_is_ops_authorized_and_transactional(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            tmp = Path(tmp_text)

            created = self.clone_fixture(tmp, "packet-create-success")
            packet_id = "LM-PACKET-CREATE-FIXTURE"
            draft_rel = f"program/packet_drafts/{packet_id}.json"
            target_rel = f"program/packets/{packet_id}.json"
            start = run(
                created,
                "./foundationctl", "session-start",
                "--actor", "codex-sol", "--provider", "other",
                "--packet", "OPS-CONTROL-PLANE", "--role", "integrator",
                "--mode", "write", "--path", draft_rel,
                "--path", target_rel, "--path", "program/events",
                expect=0,
            )
            sid = start.stdout.splitlines()[0]
            draft = created / draft_rel
            draft.parent.mkdir(parents=True, exist_ok=True)
            draft.write_text(
                json.dumps(self.packet_create_draft(packet_id), indent=2) + "\n",
                encoding="utf-8",
            )
            result = run(
                created,
                "./foundationctl", "packet-create",
                "--session", sid, "--spec", draft_rel,
                "--reason", "integration-test bootstrap",
                expect=0,
            )
            self.assertIn(f"created {packet_id}", result.stdout)
            self.assertFalse(draft.exists())
            packet = json.loads((created / target_rel).read_text(encoding="utf-8"))
            self.assertEqual(len(packet["history"]), 1)
            initial = packet["history"][0]
            self.assertTrue(initial["initial"])
            event_path = created / "program/events" / f"{initial['event_id']}.json"
            event = json.loads(event_path.read_text(encoding="utf-8"))
            self.assertEqual(event["packet"], packet_id)
            self.assertEqual(event["payload"]["action"], "packet-created")
            self.assertEqual(event["payload"]["session"], sid)
            self.assertEqual(event["payload"]["authorized_by_packet"], "OPS-CONTROL-PLANE")
            self.assertEqual(event["payload"]["authorized_by_role"], "integrator")
            candidate_core = self.packet_create_draft(packet_id)
            candidate_core.pop("history")
            self.assertEqual(
                event["payload"]["candidate_sha256"],
                self.canonical_sha256(candidate_core),
            )
            self.assertEqual(initial["actor"], event["actor"])
            self.assertEqual(initial["at"], event["at"])
            self.assertEqual(initial["reason"], event["payload"]["reason"])
            run(created, "./foundationctl", "check", "--strict", expect=0)

            # A content-valid event that lies about the authorizing OPS role must
            # fail the custom authority binding, not merely the event hash check.
            original_packet = json.dumps(packet, indent=2) + "\n"
            original_event = json.dumps(event, indent=2) + "\n"
            forged = json.loads(original_event)
            forged["payload"]["authorized_by_role"] = "orchestrator"
            forged = self.rehash_event(forged)
            event_path.unlink()
            forged_path = event_path.with_name(f"{forged['id']}.json")
            forged_path.write_text(json.dumps(forged, indent=2) + "\n", encoding="utf-8")
            packet["history"][0]["event_id"] = forged["id"]
            (created / target_rel).write_text(
                json.dumps(packet, indent=2) + "\n", encoding="utf-8"
            )
            authority_fail = run(created, "./foundationctl", "check", "--strict")
            self.assertEqual(authority_fail.returncode, 1)
            self.assertIn("was not assigned the claimed OPS role", authority_fail.stdout)
            forged_path.unlink()
            event_path.write_text(original_event, encoding="utf-8")
            (created / target_rel).write_text(original_packet, encoding="utf-8")

            # Packet and creation event are one birth transaction in Git too.
            run(created, "git", "add", target_rel, str(event_path.relative_to(created)), expect=0)
            run(created, "git", "commit", "-m", "create packet fixture", expect=0)
            run(created, "./foundationctl", "check", "--strict", expect=0)

            # Later mutable packet metadata does not invalidate the birth hash;
            # validation reconstructs it from the introducing packet blob.
            evolved = json.loads((created / target_rel).read_text(encoding="utf-8"))
            evolved["next_action"] = "A later lifecycle action changed this mutable field."
            (created / target_rel).write_text(
                json.dumps(evolved, indent=2) + "\n", encoding="utf-8"
            )
            run(created, "./foundationctl", "check", "--strict", expect=0)

            rejected = self.clone_fixture(tmp, "packet-create-rejected")
            bad_id = "LM-PACKET-CREATE-BAD"
            bad_draft_rel = f"program/packet_drafts/{bad_id}.json"
            bad_target_rel = f"program/packets/{bad_id}.json"
            start = run(
                rejected,
                "./foundationctl", "session-start",
                "--actor", "codex-sol", "--provider", "other",
                "--packet", "OPS-CONTROL-PLANE", "--role", "integrator",
                "--mode", "write", "--path", bad_draft_rel,
                "--path", bad_target_rel, "--path", "program/events",
                expect=0,
            )
            sid = start.stdout.splitlines()[0]
            bad = self.packet_create_draft(bad_id)
            bad["claim_ids"] = ["LM-NOT-A-REAL-CLAIM"]
            bad_draft = rejected / bad_draft_rel
            bad_draft.parent.mkdir(parents=True, exist_ok=True)
            bad_draft.write_text(json.dumps(bad, indent=2) + "\n", encoding="utf-8")
            before_events = set((rejected / "program/events").glob("*.json"))
            blocked = run(
                rejected,
                "./foundationctl", "packet-create",
                "--session", sid, "--spec", bad_draft_rel,
                "--reason", "must fail prospectively",
            )
            self.assertEqual(blocked.returncode, 2)
            self.assertIn("would leave an invalid program", blocked.stderr)
            self.assertTrue(bad_draft.exists())
            self.assertFalse((rejected / bad_target_rel).exists())
            self.assertEqual(before_events, set((rejected / "program/events").glob("*.json")))

    def test_packet_create_requires_authority_scope_and_serializes(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            tmp = Path(tmp_text)
            guarded = self.clone_fixture(tmp, "packet-create-guards")

            missing_id = "LM-PACKET-CREATE-NO-EVENT-LEASE"
            missing_draft_rel = f"program/packet_drafts/{missing_id}.json"
            missing_target_rel = f"program/packets/{missing_id}.json"
            start = run(
                guarded,
                "./foundationctl", "session-start",
                "--actor", "codex-sol", "--provider", "other",
                "--packet", "OPS-CONTROL-PLANE", "--role", "integrator",
                "--mode", "write", "--path", missing_draft_rel,
                "--path", missing_target_rel,
                expect=0,
            )
            missing_sid = start.stdout.splitlines()[0]
            missing_draft = guarded / missing_draft_rel
            missing_draft.parent.mkdir(parents=True, exist_ok=True)
            missing_draft.write_text(
                json.dumps(self.packet_create_draft(missing_id), indent=2) + "\n",
                encoding="utf-8",
            )
            malformed = self.packet_create_draft(missing_id)
            malformed["stage"] = None
            missing_draft.write_text(json.dumps(malformed, indent=2) + "\n", encoding="utf-8")
            blocked = run(
                guarded,
                "./foundationctl", "packet-create",
                "--session", missing_sid, "--spec", missing_draft_rel,
                "--reason", "malformed stage must fail cleanly",
            )
            self.assertEqual(blocked.returncode, 2)
            self.assertIn("packet draft stage must be a string", blocked.stderr)
            malformed = self.packet_create_draft(missing_id)
            malformed["claim_ids"] = None
            missing_draft.write_text(json.dumps(malformed, indent=2) + "\n", encoding="utf-8")
            blocked = run(
                guarded,
                "./foundationctl", "packet-create",
                "--session", missing_sid, "--spec", missing_draft_rel,
                "--reason", "malformed collection must fail cleanly",
            )
            self.assertEqual(blocked.returncode, 2)
            self.assertIn("packet draft fails schema preflight", blocked.stderr)
            self.assertIn("claim_ids", blocked.stderr)
            missing_draft.write_text(
                json.dumps(self.packet_create_draft(missing_id), indent=2) + "\n",
                encoding="utf-8",
            )
            blocked = run(
                guarded,
                "./foundationctl", "packet-create",
                "--session", missing_sid, "--spec", missing_draft_rel,
                "--reason", "events lease is mandatory",
            )
            self.assertEqual(blocked.returncode, 2)
            self.assertIn("no lease covering 'program/events'", blocked.stderr)
            self.assertTrue(missing_draft.exists())
            self.assertFalse((guarded / missing_target_rel).exists())

            wrong_repo = self.clone_fixture(tmp, "packet-create-wrong-role")
            wrong_role_id = "LM-PACKET-CREATE-WRONG-ROLE"
            wrong_draft_rel = f"program/packet_drafts/{wrong_role_id}.json"
            wrong_target_rel = f"program/packets/{wrong_role_id}.json"
            start = run(
                wrong_repo,
                "./foundationctl", "session-start",
                "--actor", "codex-sol", "--provider", "other",
                "--packet", "OPS-CONTROL-PLANE", "--role", "builder",
                "--mode", "write", "--path", wrong_draft_rel,
                "--path", wrong_target_rel, "--path", "program/events",
                expect=0,
            )
            wrong_sid = start.stdout.splitlines()[0]
            wrong_draft = wrong_repo / wrong_draft_rel
            wrong_draft.parent.mkdir(parents=True, exist_ok=True)
            wrong_draft.write_text(
                json.dumps(self.packet_create_draft(wrong_role_id), indent=2) + "\n",
                encoding="utf-8",
            )
            blocked = run(
                wrong_repo,
                "./foundationctl", "packet-create",
                "--session", wrong_sid, "--spec", wrong_draft_rel,
                "--reason", "builder cannot bootstrap packets",
            )
            self.assertEqual(blocked.returncode, 2)
            self.assertIn("session role builder cannot perform", blocked.stderr)
            self.assertTrue(wrong_draft.exists())
            self.assertFalse((wrong_repo / wrong_target_rel).exists())

            raced = self.clone_fixture(tmp, "packet-create-race")
            race_id = "LM-PACKET-CREATE-RACE"
            race_draft_rel = f"program/packet_drafts/{race_id}.json"
            race_target_rel = f"program/packets/{race_id}.json"
            start = run(
                raced,
                "./foundationctl", "session-start",
                "--actor", "codex-sol", "--provider", "other",
                "--packet", "OPS-CONTROL-PLANE", "--role", "integrator",
                "--mode", "write", "--path", race_draft_rel,
                "--path", race_target_rel, "--path", "program/events",
                expect=0,
            )
            race_sid = start.stdout.splitlines()[0]
            race_draft = self.packet_create_draft(race_id)
            race_draft["stage"] = "scout"
            race_path = raced / race_draft_rel
            race_path.parent.mkdir(parents=True, exist_ok=True)
            race_path.write_text(json.dumps(race_draft, indent=2) + "\n", encoding="utf-8")
            before_events = set((raced / "program/events").glob("*.json"))
            command = [
                "./foundationctl", "packet-create",
                "--session", race_sid, "--spec", race_draft_rel,
                "--reason", "two callers, one birth",
            ]
            procs = [
                subprocess.Popen(
                    command, cwd=raced, text=True,
                    stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                )
                for _ in range(2)
            ]
            outputs = [proc.communicate() for proc in procs]
            results = [
                (proc.returncode, stdout, stderr)
                for proc, (stdout, stderr) in zip(procs, outputs)
            ]
            returncodes = sorted(proc.returncode for proc in procs)
            self.assertEqual(returncodes, [0, 2], results)
            self.assertTrue((raced / race_target_rel).exists())
            self.assertFalse(race_path.exists())
            after_events = set((raced / "program/events").glob("*.json"))
            self.assertEqual(len(after_events - before_events), 1)
            run(raced, "./foundationctl", "check", "--strict", expect=0)

    def test_packet_create_recovers_exact_uncommitted_orphan(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            repo = self.clone_fixture(Path(tmp_text), "packet-create-recovery")
            packet_id = "LM-PACKET-CREATE-RECOVERY"
            draft_rel = f"program/packet_drafts/{packet_id}.json"
            target_rel = f"program/packets/{packet_id}.json"
            start = run(
                repo,
                "./foundationctl", "session-start",
                "--actor", "codex-sol", "--provider", "other",
                "--packet", "OPS-CONTROL-PLANE", "--role", "integrator",
                "--mode", "write", "--path", draft_rel,
                "--path", target_rel, "--path", "program/events",
                expect=0,
            )
            sid = start.stdout.splitlines()[0]
            common_text = run(
                repo, "git", "rev-parse", "--git-common-dir", expect=0
            ).stdout.strip()
            common = Path(common_text)
            if not common.is_absolute():
                common = (repo / common).resolve()
            session_path = common / "foundation-coordination-v1" / "sessions" / f"{sid}.json"
            session_record = json.loads(session_path.read_text(encoding="utf-8"))
            candidate = self.packet_create_draft(packet_id)
            draft_path = repo / draft_rel
            draft_path.parent.mkdir(parents=True, exist_ok=True)
            draft_path.write_text(json.dumps(candidate, indent=2) + "\n", encoding="utf-8")
            candidate_core = dict(candidate)
            candidate_core.pop("history")
            reason = "resume the exact event-first birth"
            event = {
                "schema_version": 1,
                "kind": "decision",
                "packet": packet_id,
                "actor": "codex-sol",
                "at": session_record["started_at"],
                "commit": run(repo, "git", "rev-parse", "HEAD", expect=0).stdout.strip(),
                "branch": run(repo, "git", "branch", "--show-current", expect=0).stdout.strip(),
                "payload": {
                    "session": sid,
                    "action": "packet-created",
                    "stage": "scout",
                    "reason": reason,
                    "authorized_by_packet": "OPS-CONTROL-PLANE",
                    "authorized_by_role": "integrator",
                    "candidate_sha256": self.canonical_sha256(candidate_core),
                },
                "id": (
                    "20260718T020000Z-LM-PACKET-CREATE-RECOVERY-"
                    "decision-placeholder"
                ),
            }
            event = self.rehash_event(event)
            event_path = repo / "program/events" / f"{event['id']}.json"
            event_path.write_text(json.dumps(event, indent=2) + "\n", encoding="utf-8")
            stranded = run(repo, "./foundationctl", "check", "--strict")
            self.assertEqual(stranded.returncode, 1)
            self.assertIn("unknown packet", stranded.stdout)
            self.assertIn("not referenced by packet history", stranded.stdout)

            started = dt.datetime.fromisoformat(
                session_record["started_at"].replace("Z", "+00:00")
            )
            expired_at = started + dt.timedelta(seconds=1)
            session_record["expires_at"] = expired_at.isoformat().replace("+00:00", "Z")
            session_record["status"] = "expired"
            session_record["ended_at"] = session_record["expires_at"]
            session_path.write_text(
                json.dumps(session_record, indent=2, sort_keys=True) + "\n",
                encoding="utf-8",
            )

            wrong_retry = run(
                repo,
                "./foundationctl", "packet-create",
                "--session", sid, "--spec", draft_rel,
                "--reason", "changed reason must not recover",
            )
            self.assertEqual(wrong_retry.returncode, 2)
            self.assertIn(f"session {sid} is not active", wrong_retry.stderr)
            self.assertTrue(draft_path.exists())
            self.assertFalse((repo / target_rel).exists())

            before_events = set((repo / "program/events").glob("*.json"))
            recovered = run(
                repo,
                "./foundationctl", "packet-create",
                "--session", sid, "--spec", draft_rel,
                "--reason", reason,
                expect=0,
            )
            self.assertIn(f"recovered {packet_id}", recovered.stdout)
            self.assertFalse(draft_path.exists())
            self.assertTrue((repo / target_rel).exists())
            self.assertEqual(before_events, set((repo / "program/events").glob("*.json")))
            recovered_session = json.loads(session_path.read_text(encoding="utf-8"))
            self.assertEqual(recovered_session["status"], "active")
            self.assertEqual(
                recovered_session["recovery_original_expires_at"],
                session_record["expires_at"],
            )
            self.assertIn("recovered_at", recovered_session)
            self.assertIn("reactivated this lease", recovered_session["recovery_note"])
            run(repo, "./foundationctl", "check", "--strict", expect=0)

    def test_packet_create_rejects_split_git_birth(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            repo = self.clone_fixture(Path(tmp_text), "packet-create-split-intro")
            packet_id = "LM-PACKET-CREATE-SPLIT"
            draft_rel = f"program/packet_drafts/{packet_id}.json"
            target_rel = f"program/packets/{packet_id}.json"
            start = run(
                repo,
                "./foundationctl", "session-start",
                "--actor", "codex-sol", "--provider", "other",
                "--packet", "OPS-CONTROL-PLANE", "--role", "integrator",
                "--mode", "write", "--path", draft_rel,
                "--path", target_rel, "--path", "program/events",
                expect=0,
            )
            sid = start.stdout.splitlines()[0]
            draft = self.packet_create_draft(packet_id)
            draft["stage"] = "scout"
            draft_path = repo / draft_rel
            draft_path.parent.mkdir(parents=True, exist_ok=True)
            draft_path.write_text(json.dumps(draft, indent=2) + "\n", encoding="utf-8")
            run(
                repo,
                "./foundationctl", "packet-create",
                "--session", sid, "--spec", draft_rel,
                "--reason", "split commits must fail",
                expect=0,
            )
            packet = json.loads((repo / target_rel).read_text(encoding="utf-8"))
            event_rel = f"program/events/{packet['history'][0]['event_id']}.json"
            run(repo, "git", "add", event_rel, expect=0)
            run(repo, "git", "commit", "-m", "incorrectly commit event alone", expect=0)
            split = run(repo, "./foundationctl", "check", "--strict")
            self.assertEqual(split.returncode, 1)
            self.assertIn("were not introduced together", split.stdout)
            run(repo, "git", "add", target_rel, expect=0)
            run(repo, "git", "commit", "-m", "incorrectly commit packet later", expect=0)
            still_split = run(repo, "./foundationctl", "check", "--strict")
            self.assertEqual(still_split.returncode, 1)
            self.assertIn("were not introduced together", still_split.stdout)

    def test_packet_create_binds_authorization_to_birth_parent(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            repo = self.clone_fixture(Path(tmp_text), "packet-create-birth-parent")
            packet_id = "LM-PACKET-CREATE-BIRTH-PARENT"
            draft_rel = f"program/packet_drafts/{packet_id}.json"
            target_rel = f"program/packets/{packet_id}.json"
            start = run(
                repo,
                "./foundationctl", "session-start",
                "--actor", "codex-sol", "--provider", "other",
                "--packet", "OPS-CONTROL-PLANE", "--role", "integrator",
                "--mode", "write", "--path", draft_rel,
                "--path", target_rel, "--path", "program/events",
                expect=0,
            )
            sid = start.stdout.splitlines()[0]
            draft_path = repo / draft_rel
            draft_path.parent.mkdir(parents=True, exist_ok=True)
            draft_path.write_text(
                json.dumps(self.packet_create_draft(packet_id), indent=2) + "\n",
                encoding="utf-8",
            )
            run(
                repo,
                "./foundationctl", "packet-create",
                "--session", sid, "--spec", draft_rel,
                "--reason", "birth must immediately follow authorization HEAD",
                expect=0,
            )
            packet = json.loads((repo / target_rel).read_text(encoding="utf-8"))
            event_rel = f"program/events/{packet['history'][0]['event_id']}.json"

            readme = repo / "README.md"
            readme.write_text(
                readme.read_text(encoding="utf-8") + "\nIntervening fixture commit.\n",
                encoding="utf-8",
            )
            run(repo, "git", "add", "README.md", expect=0)
            run(repo, "git", "commit", "-m", "intervene before packet birth", expect=0)
            run(repo, "git", "add", target_rel, event_rel, expect=0)
            run(repo, "git", "commit", "-m", "late packet birth", expect=0)
            stale = run(repo, "./foundationctl", "check", "--strict")
            self.assertEqual(stale.returncode, 1)
            self.assertIn(
                "authorization commit is not the first parent", stale.stdout
            )

    def test_packet_creation_legacy_is_exact_and_dates_cannot_bypass(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            repo = self.clone_fixture(Path(tmp_text), "packet-create-legacy")
            c9_path = repo / "program/packets/LM-N2-C9-CONTINUATION.json"
            original_c9 = c9_path.read_text(encoding="utf-8")
            c9 = json.loads(original_c9)
            c9["history"][0]["reason"] += " forged"
            c9_path.write_text(json.dumps(c9, indent=2) + "\n", encoding="utf-8")
            drift = run(repo, "./foundationctl", "check", "--strict")
            self.assertEqual(drift.returncode, 1)
            self.assertIn("legacy packet-created history drift", drift.stdout)
            c9_path.write_text(original_c9, encoding="utf-8")
            run(repo, "./foundationctl", "check", "--strict", expect=0)

            policy_path = repo / "program/policy.json"
            original_policy = policy_path.read_text(encoding="utf-8")
            policy = json.loads(original_policy)
            policy["legacy_allowlist"]["packet_creation_events"][
                "20990101T000000Z-FORGED-decision-deadbeefdead"
            ] = "0" * 64
            policy_path.write_text(json.dumps(policy, indent=2) + "\n", encoding="utf-8")
            expanded = run(repo, "./foundationctl", "check", "--strict")
            self.assertEqual(expanded.returncode, 1)
            self.assertIn("migration set drifts from code-pinned set", expanded.stdout)
            policy_path.write_text(original_policy, encoding="utf-8")
            run(repo, "./foundationctl", "check", "--strict", expect=0)

            old_id = "LM-PACKET-CREATE-OLD-SHAPE"
            old_target = repo / f"program/packets/{old_id}.json"
            old_packet = self.packet_create_draft(old_id)
            old_packet["stage"] = "scout"
            at = "2020-01-01T00:00:00Z"
            reason = "forged timestamp and hand-authored event"
            event = {
                "schema_version": 1,
                "kind": "decision",
                "packet": old_id,
                "actor": "forger",
                "at": at,
                "commit": run(repo, "git", "rev-parse", "HEAD", expect=0).stdout.strip(),
                "branch": run(repo, "git", "branch", "--show-current", expect=0).stdout.strip(),
                "payload": {
                    "session": "forged-session",
                    "action": "packet-created",
                    "stage": "scout",
                    "reason": reason,
                },
                "id": "20200101T000000Z-LM-PACKET-CREATE-OLD-SHAPE-decision-placeholder",
            }
            event = self.rehash_event(event)
            old_packet["history"] = [{
                "stage": "scout", "at": at, "actor": "forger",
                "reason": reason, "initial": True, "event_id": event["id"],
            }]
            old_target.write_text(json.dumps(old_packet, indent=2) + "\n", encoding="utf-8")
            old_event_path = repo / "program/events" / f"{event['id']}.json"
            old_event_path.write_text(json.dumps(event, indent=2) + "\n", encoding="utf-8")
            old_shape = run(repo, "./foundationctl", "check", "--strict")
            self.assertEqual(old_shape.returncode, 1)
            self.assertIn("packet creation lacks OPS authority", old_shape.stdout)
            old_event_path.unlink()

            old_packet["history"][0].pop("event_id")
            old_target.write_text(json.dumps(old_packet, indent=2) + "\n", encoding="utf-8")
            run(repo, "git", "add", str(old_target.relative_to(repo)), expect=0)
            env = os.environ.copy()
            env["GIT_AUTHOR_DATE"] = "2020-01-01T00:00:00Z"
            env["GIT_COMMITTER_DATE"] = "2020-01-01T00:00:00Z"
            committed = subprocess.run(
                ["git", "commit", "-m", "backdated forged packet"],
                cwd=repo, text=True, capture_output=True, env=env, check=False,
            )
            self.assertEqual(committed.returncode, 0, committed.stderr)
            backdated = run(repo, "./foundationctl", "check", "--strict")
            self.assertEqual(backdated.returncode, 1)
            self.assertIn(
                "every non-legacy initial packet requires a packet-created decision event",
                backdated.stdout,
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
            packet_path = freeze / "program/packets/FND-LEAN-MIND-BRIDGES.json"
            packet = json.loads(packet_path.read_text(encoding="utf-8"))
            packet["roles"]["referee"] = "fixture-referee"
            packet["artifacts"] = []
            packet_path.write_text(json.dumps(packet, indent=2) + "\n", encoding="utf-8")
            run(freeze, "git", "add", str(packet_path.relative_to(freeze)), expect=0)
            run(freeze, "git", "commit", "-m", "freeze fixture", expect=0)
            start = run(
                freeze,
                "./foundationctl", "session-start",
                "--actor", "fixture-referee", "--provider", "other",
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
            self.assertIn("candidate has uncommitted paths", blocked.stderr)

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
            repo = self.clone_fixture(tmp, "repo")

            packet_path = repo / "program/packets/FND-LEAN-MIND-BRIDGES.json"
            packet = json.loads(packet_path.read_text(encoding="utf-8"))
            packet["roles"]["author"] = "actor-a"
            packet["roles"]["builder"] = "actor-b"
            packet["roles"]["referee"] = "actor-c"
            packet_path.write_text(json.dumps(packet, indent=2) + "\n", encoding="utf-8")
            run(repo, "git", "add", "-A", expect=0)
            run(repo, "git", "commit", "-m", "integration fixture", expect=0)
            run(repo, "git", "branch", "-M", "codex/integration-a", expect=0)
            run(repo, "./foundationctl", "check", "--strict", expect=0)

            worktree_b = tmp / "worktree-b"
            run(repo, "git", "worktree", "add", "-b", "codex/integration-b", str(worktree_b), "HEAD", expect=0)

            start_a = run(
                repo,
                "./foundationctl", "session-start",
                "--actor", "actor-a", "--provider", "other",
                "--packet", "FND-LEAN-MIND-BRIDGES", "--role", "author",
                "--mode", "write", "--path", "program/claims",
                expect=0,
            )
            session_a = start_a.stdout.splitlines()[0]

            same_worktree = run(
                repo,
                "./foundationctl", "session-start",
                "--actor", "actor-b", "--provider", "other",
                "--packet", "FND-LEAN-MIND-BRIDGES", "--role", "builder",
                "--mode", "write", "--path", "Foundation/Rung0_Substrate",
            )
            self.assertEqual(same_worktree.returncode, 2)
            self.assertIn("one writer per worktree", same_worktree.stderr)

            alias = run(
                worktree_b,
                "./foundationctl", "session-start",
                "--actor", "actor-b", "--provider", "other",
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
                "--actor", "actor-c", "--provider", "other",
                "--packet", "FND-LEAN-MIND-BRIDGES", "--role", "referee",
                "--mode", "write", "--path", "Foundation/Meta.lean",
                "--path", "program/packets/FND-LEAN-MIND-BRIDGES.json",
                expect=0,
            )
            fnd_referee_session = fnd_referee_start.stdout.splitlines()[0]
            no_evidence = run(
                worktree_b,
                "./foundationctl", "transition",
                "--packet", "FND-LEAN-MIND-BRIDGES", "--to", "frozen",
                "--session", fnd_referee_session, "--reason", "no review event",
            )
            self.assertEqual(no_evidence.returncode, 2)
            self.assertIn("lacks a matching content-addressed evidence event", no_evidence.stderr)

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
            self.assertIn("unassigned", unassigned.stderr)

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

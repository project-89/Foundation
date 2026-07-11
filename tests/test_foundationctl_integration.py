import json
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

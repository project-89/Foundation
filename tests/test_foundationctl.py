import importlib.machinery
import importlib.util
import json
import os
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LOADER = importlib.machinery.SourceFileLoader("foundationctl_module", str(ROOT / "foundationctl"))
SPEC = importlib.util.spec_from_loader(LOADER.name, LOADER)
assert SPEC is not None
CTL = importlib.util.module_from_spec(SPEC)
LOADER.exec_module(CTL)


class ProgramValidationTests(unittest.TestCase):
    def test_committed_program_is_strictly_valid(self):
        errors, warnings, context = CTL.validate_program(strict=True)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])
        self.assertEqual(len(context["proof_decls"]), 166)
        self.assertGreaterEqual(len(context["claims"]), 15)
        self.assertGreaterEqual(len(context["architecture"]["organs"]), 12)

    def test_generated_views_are_deterministic(self):
        errors, _, context = CTL.validate_program(strict=True)
        self.assertEqual(errors, [])
        status_a = CTL.generated_status(context)
        status_b = CTL.generated_status(context)
        graph_a = CTL.stable_json(CTL.generated_graph(context))
        graph_b = CTL.stable_json(CTL.generated_graph(context))
        self.assertEqual(status_a, status_b)
        self.assertEqual(graph_a, graph_b)
        self.assertEqual(status_a, CTL.GENERATED_STATUS.read_text(encoding="utf-8"))
        self.assertEqual(graph_a, CTL.GENERATED_GRAPH.read_text(encoding="utf-8"))

    def test_write_scope_collision_is_prefix_aware(self):
        self.assertTrue(CTL.scopes_overlap("program", "program/claims"))
        self.assertTrue(CTL.scopes_overlap("*", "Foundation"))
        self.assertFalse(CTL.scopes_overlap("program", "Foundation"))
        self.assertFalse(CTL.scopes_overlap("experiments/n2", "experiments/ear"))

    def test_write_scope_rejects_escape_and_glob_ambiguity(self):
        self.assertEqual(CTL.checked_scope("program/claims"), "program/claims")
        with self.assertRaises(CTL.ProgramError):
            CTL.checked_scope("../parent")
        with self.assertRaises(CTL.ProgramError):
            CTL.checked_scope("program/*.json")

    def test_expired_sessions_are_reaped(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            path = home / "sessions" / "expired.json"
            path.parent.mkdir(parents=True)
            path.write_text(
                json.dumps(
                    {
                        "id": "expired",
                        "actor": "test",
                        "status": "active",
                        "expires_at": "2000-01-01T00:00:00Z",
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


if __name__ == "__main__":
    unittest.main()

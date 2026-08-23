from __future__ import annotations

import hashlib
import json
import unittest
from collections import Counter
from pathlib import Path

from experiments.lm_core.command_center import research_intake, work_objects


ROOT = Path(__file__).resolve().parents[3]


class ResearchIntakeTests(unittest.TestCase):
    def test_unified_snapshot_preserves_all_known_intake_surfaces(self) -> None:
        snapshot = research_intake.snapshot(ROOT)
        self.assertEqual(snapshot["count"], 48)
        self.assertEqual(
            Counter(row["status"] for row in snapshot["proposals"]),
            {
                "adopted_for_scoping": 27,
                "queued_for_human_scoping": 2,
                "queued_for_scoping": 8,
                "staged_for_adoption": 11,
            },
        )
        self.assertFalse(snapshot["action_authorized"])
        self.assertFalse(snapshot["execution_authorized"])
        self.assertFalse(snapshot["credit"])

    def test_snapshot_and_each_projection_are_content_addressed(self) -> None:
        snapshot = research_intake.snapshot(ROOT)
        ids = [row["intake_id"] for row in snapshot["proposals"]]
        self.assertEqual(len(ids), len(set(ids)))
        for row in snapshot["proposals"]:
            unsigned = dict(row)
            claimed = unsigned.pop("intake_projection_sha256")
            actual = hashlib.sha256(work_objects.stable_json_bytes(unsigned)).hexdigest()
            self.assertEqual(actual, claimed)
        unsigned_snapshot = dict(snapshot)
        claimed_snapshot = unsigned_snapshot.pop("snapshot_sha256")
        actual_snapshot = hashlib.sha256(
            work_objects.stable_json_bytes(unsigned_snapshot)
        ).hexdigest()
        self.assertEqual(actual_snapshot, claimed_snapshot)

    def test_native_records_are_enriched_not_duplicated(self) -> None:
        snapshot = research_intake.snapshot(ROOT)
        native = [
            row for row in snapshot["proposals"]
            if row["authority"] == "unadjudicated_agent_proposal"
        ]
        self.assertEqual(len(native), 34)
        self.assertEqual(sum(row["adoption"] is not None for row in native), 27)
        self.assertEqual(sum(bool(row["legacy_sources"]) for row in native), 34)

    def test_snapshot_matches_machine_schema(self) -> None:
        schema = json.loads(
            (ROOT / "program/schema/research_intake_snapshot.schema.json").read_text()
        )
        self.assertEqual(
            work_objects.schema_errors(research_intake.snapshot(ROOT), schema), []
        )


if __name__ == "__main__":
    unittest.main()

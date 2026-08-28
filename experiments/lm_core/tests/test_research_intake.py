from __future__ import annotations

import hashlib
import json
import subprocess
import tempfile
import unittest
from collections import Counter
from pathlib import Path

from experiments.lm_core.command_center import research_backlog, research_intake, work_objects


ROOT = Path(__file__).resolve().parents[3]


class ResearchIntakeTests(unittest.TestCase):
    def test_canonical_cli_is_separate_from_activation_bound_runtime(self) -> None:
        args = research_intake.build_parser().parse_args(["check", "--json"])
        self.assertEqual(args.intake_command, "check")
        completed = subprocess.run(
            ["./researchctl", "intake", "check", "--json"],
            cwd=ROOT,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        reported = json.loads(completed.stdout)
        snapshot = research_intake.snapshot(ROOT)
        self.assertEqual(reported["count"], snapshot["count"])
        self.assertEqual(reported["snapshot_sha256"], snapshot["snapshot_sha256"])

    def test_minimum_card_needs_no_hypothesis_or_experiment_contract(self) -> None:
        proposal = {
            "domain_id": "living_mind",
            "subdomain_id": "nursery_architecture",
            "title": "A small signal from the workshop floor",
            "summary": "Save it now; scope and test it later.",
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "intake.json"
            path.write_text(json.dumps(proposal), encoding="utf-8")
            result = research_backlog.add_proposal(
                ROOT, path, actor="scout", provider="openai", dry_run=True
            )
        self.assertEqual(result["status"], "dry_run")
        self.assertRegex(result["proposal_id"], r"^RSCH-[0-9a-f]{20}$")

    def test_unified_snapshot_preserves_all_known_intake_surfaces(self) -> None:
        snapshot = research_intake.snapshot(ROOT)
        status_counts = Counter(row["status"] for row in snapshot["proposals"])
        self.assertEqual(snapshot["count"], len(snapshot["proposals"]))
        self.assertEqual(sum(status_counts.values()), snapshot["count"])
        self.assertEqual(
            set(status_counts),
            {
                "adopted_for_scoping",
                "queued_for_human_scoping",
                "queued_for_scoping",
                "staged_for_adoption",
            },
        )
        self.assertTrue(all(count > 0 for count in status_counts.values()))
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
        native_by_id = {row["intake_id"]: row for row in native}
        backlog_ids = {
            row["proposal_id"] for row in research_backlog.load_backlog(ROOT)
        }
        self.assertEqual(set(native_by_id), backlog_ids)

        adopted_ids: set[str] = set()
        for root in research_intake.ADOPTED_PROGRAMS:
            decision = json.loads((ROOT / root / "ADOPTION_DECISION.json").read_text())
            adopted_ids.update(decision["adopted_proposal_ids"])
        self.assertEqual(
            {row["intake_id"] for row in native if row["adoption"] is not None},
            adopted_ids,
        )

        legacy_enriched_ids = set(adopted_ids)
        for legacy in research_intake._proposal_directory(
            ROOT, research_intake.TRANSFORMER_ROOT
        ):
            matches = [
                row["intake_id"]
                for row in native
                if row["title"] == legacy["title"]
                and row["summary"] == legacy["summary"]
            ]
            self.assertEqual(len(matches), 1)
            legacy_enriched_ids.add(matches[0])
        self.assertEqual(
            {row["intake_id"] for row in native if row["legacy_sources"]},
            legacy_enriched_ids,
        )

    def test_snapshot_matches_machine_schema(self) -> None:
        schema = json.loads(
            (ROOT / "program/schema/research_intake_snapshot.schema.json").read_text()
        )
        self.assertEqual(
            work_objects.schema_errors(research_intake.snapshot(ROOT), schema), []
        )


if __name__ == "__main__":
    unittest.main()

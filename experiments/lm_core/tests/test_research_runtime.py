from __future__ import annotations

import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest import mock

from experiments.lm_core.command_center import research_runtime as runtime


class ResearchRuntimeTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.coord = self.root / "coord"

    def tearDown(self) -> None:
        self.temp.cleanup()

    def test_run_command_id_does_not_replace_subcommand_dispatch(self) -> None:
        args = runtime.build_parser().parse_args([
            "run", "--work", "lmw2-" + "9" * 32, "--command", "FOCUSED_PASS"
        ])
        self.assertEqual(args.command, "run")
        self.assertEqual(args.command_id, "FOCUSED_PASS")

    def add_review(self, work_id: str, digest: str, kind: str, verdict: str) -> None:
        path = self.root / "program/living_mind/work_objects" / work_id / "review" / f"{digest}.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            json.dumps({"work_id": work_id, "review_kind": kind, "verdict": verdict}),
            encoding="utf-8",
        )

    def test_default_plan_selects_nothing_and_auto_is_bounded(self) -> None:
        ids = [f"lmw2-{index:032x}" for index in range(1, 6)]
        raw = {"plan_sha256": "a" * 64, "launch_candidates": [{"work_id": item} for item in ids]}
        default = runtime.bounded_plan(
            raw,
            repo_root=self.root,
            coord_home=self.coord,
            selected_work=None,
            automatic=False,
            auto_limit=3,
        )
        self.assertEqual(default["dispatch_mode"], "explicit_required")
        self.assertEqual(default["launch_candidates"], [])
        self.assertEqual(len(default["available_candidates"]), 5)

        automatic = runtime.bounded_plan(
            raw,
            repo_root=self.root,
            coord_home=self.coord,
            selected_work=None,
            automatic=True,
            auto_limit=2,
        )
        self.assertEqual(automatic["dispatch_mode"], "automatic_opt_in")
        self.assertEqual([row["work_id"] for row in automatic["launch_candidates"]], ids[:2])

    def test_explicit_plan_selects_only_requested_ready_work(self) -> None:
        first = "lmw2-" + "1" * 32
        second = "lmw2-" + "2" * 32
        raw = {"launch_candidates": [{"work_id": first}, {"work_id": second}]}
        plan = runtime.bounded_plan(
            raw,
            repo_root=self.root,
            coord_home=self.coord,
            selected_work=second,
            automatic=False,
            auto_limit=3,
        )
        self.assertEqual(plan["dispatch_mode"], "explicit")
        self.assertEqual(plan["launch_candidates"], [{"work_id": second}])

    def test_explicit_operator_may_acknowledge_only_a_grandfather_only_block(self) -> None:
        work_id = "lmw2-" + "6" * 32
        raw = {
            "launch_candidates": [],
            "work": [{
                "work_id": work_id,
                "stage": "registered",
                "readiness": "forensic_required",
                "readiness_reasons": ["intersects_frozen_grandfather"],
                "active_conflict_ids": [],
                "incomplete_dependency_ids": [],
                "next_role": "producer",
            }],
        }
        plan = runtime.bounded_plan(
            raw,
            repo_root=self.root,
            coord_home=self.coord,
            selected_work=work_id,
            automatic=False,
            auto_limit=3,
            acknowledge_grandfather=True,
        )
        self.assertEqual(plan["launch_candidates"][0]["work_id"], work_id)
        self.assertEqual(plan["operator_override"]["scope"], "explicit_single_work_only")

        raw["work"][0]["active_conflict_ids"] = ["lmw2-" + "7" * 32]
        with self.assertRaises(runtime.ResearchRuntimeError):
            runtime.bounded_plan(
                raw,
                repo_root=self.root,
                coord_home=self.coord,
                selected_work=work_id,
                automatic=False,
                auto_limit=3,
                acknowledge_grandfather=True,
            )

        with self.assertRaisesRegex(
            runtime.ResearchRuntimeError, "requires one explicit --work"
        ):
            runtime.bounded_plan(
                raw,
                repo_root=self.root,
                coord_home=self.coord,
                selected_work=None,
                automatic=True,
                auto_limit=3,
                acknowledge_grandfather=True,
            )

    def test_two_reviews_per_kind_then_budget_closes(self) -> None:
        work_id = "lmw2-" + "3" * 32
        self.add_review(work_id, "a" * 64, "software", "FATAL")
        first = runtime.review_budget(self.root, work_id)
        self.assertTrue(first["kinds"]["software"]["allowed"])
        self.assertEqual(first["kinds"]["software"]["remaining"], 1)

        self.add_review(work_id, "b" * 64, "software", "PASS")
        second = runtime.review_budget(self.root, work_id)
        self.assertFalse(second["kinds"]["software"]["allowed"])
        self.assertEqual(second["kinds"]["software"]["remaining"], 0)
        self.assertTrue(second["kinds"]["contract"]["allowed"])

    @mock.patch.object(runtime, "foundation_json", return_value={"verdict": "PASS"})
    @mock.patch.object(runtime, "git_value", side_effect=["c" * 40, "d" * 40])
    def test_withdrawal_is_append_only_and_suppresses_schedule(self, _git, _show) -> None:
        work_id = "lmw2-" + "4" * 32
        event = runtime.append_work_state(
            self.root,
            self.coord,
            work_id=work_id,
            state="withdrawn",
            reason="pre-candidate contract is impossible",
            actor="coordinator",
        )
        path = Path(event["path"])
        self.assertTrue(path.is_file())
        on_disk = json.loads(path.read_text(encoding="utf-8"))
        digest = on_disk.pop("event_sha256")
        self.assertEqual(digest, hashlib.sha256(runtime.stable_json(on_disk).encode()).hexdigest())

        plan = runtime.bounded_plan(
            {"launch_candidates": [{"work_id": work_id}]},
            repo_root=self.root,
            coord_home=self.coord,
            selected_work=None,
            automatic=True,
            auto_limit=3,
        )
        self.assertEqual(plan["launch_candidates"], [])
        self.assertEqual(plan["suppressed_candidates"][0]["reason"], "operationally_withdrawn")

    @mock.patch.object(runtime, "foundation_json", return_value={"verdict": "PASS"})
    @mock.patch.object(runtime, "git_value", side_effect=["c" * 40, "d" * 40, "e" * 40, "f" * 40])
    def test_resume_preserves_withdrawal_history(self, _git, _show) -> None:
        work_id = "lmw2-" + "5" * 32
        first = runtime.append_work_state(
            self.root, self.coord, work_id=work_id, state="withdrawn", reason="stop", actor="a"
        )
        second = runtime.append_work_state(
            self.root, self.coord, work_id=work_id, state="active", reason="corrected", actor="b"
        )
        self.assertNotEqual(first["path"], second["path"])
        self.assertEqual(len(list(Path(first["path"]).parent.glob("*.json"))), 2)
        self.assertEqual(runtime.latest_work_state(self.coord, work_id)["state"], "active")


if __name__ == "__main__":
    unittest.main()

from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
import unittest

from experiments.lm_core.command_center.work_slots import (
    WorkSlotError,
    build_scheduler_plan,
    build_v2_scheduler_plan,
    build_work_slots,
    canonical_json_bytes,
    load_work_slots,
)


ROOT = Path(__file__).resolve().parents[3]


def load_json(relative: str) -> dict:
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))


def work_item(
    identifier: str,
    *,
    state: str = "ready",
    priority: str = "P1",
    group: str = "experiment",
    resource_class: str | None = None,
    depends_on: list[str] | None = None,
    conflicts_with: list[str] | None = None,
) -> dict:
    item = {
        "id": identifier,
        "question_key": f"TEST:{identifier}",
        "queue_state": state,
        "priority": priority,
        "concurrency_group": group,
        "work_type": "experiment",
        "depends_on": depends_on or [],
        "conflicts_with": conflicts_with or [],
    }
    if resource_class is not None:
        item["resource_class"] = resource_class
    return item


class WorkSlotProjectionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.architecture = load_json("program/architecture/living_mind.json")
        cls.mechanisms = load_json("experiments/lm_core/mechanisms.json")
        cls.evidence = load_json("program/living_mind/evidence.json")
        cls.registry = load_json("program/living_mind/work_registry.json")

    def test_canonical_inventory_exactly_partitions_54_rungs_and_18_adapters(self) -> None:
        projection = load_work_slots(ROOT)
        self.assertEqual(projection["counts"]["rung_slots"], 54)
        self.assertEqual(projection["counts"]["adapter_slots"], 18)
        self.assertEqual(projection["counts"]["total_slots"], 72)
        self.assertGreaterEqual(projection["counts"]["needs_scoping"], 0)
        self.assertLessEqual(projection["counts"]["needs_scoping"], 72)
        ids = [slot["id"] for slot in projection["slots"]]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(sum(identifier.startswith("LMRUNG-") for identifier in ids), 54)
        self.assertEqual(sum(identifier.startswith("LMADAPTER-") for identifier in ids), 18)
        self.assertTrue(all(slot["claimable"] is False for slot in projection["slots"]))

    def test_completed_work_is_linked_without_closing_a_rung_or_adapter(self) -> None:
        registry = deepcopy(self.registry)
        registry["work_items"] = [
            work
            for work in registry["work_items"]
            if work["id"] in {"LMWORK-0001", "LMEXP-0001"}
        ]
        registry.pop("scheduler_policy", None)
        projection = build_work_slots(
            self.architecture, self.mechanisms, self.evidence, registry
        )
        slots = {slot["id"]: slot for slot in projection["slots"]}
        for slot_id in ("LMRUNG-RETENTION-1", "LMADAPTER-RETENTION"):
            slot = slots[slot_id]
            self.assertEqual(slot["linked_work_ids"], ["LMEXP-0001"])
            self.assertEqual(slot["readiness"], "work_complete_no_slot_credit")
            self.assertEqual(slot["needs_scoping_reasons"], [])

    def test_empty_slots_are_needs_scoping_even_when_prose_and_evidence_say_pass(self) -> None:
        architecture = deepcopy(self.architecture)
        world_one = next(
            rung
            for organ in architecture["organs"]
            if organ["id"] == "WORLD"
            for rung in organ["experiment_ladder"]
            if rung["id"] == "WORLD-1"
        )
        world_one["status"] = "PASS READY COMPLETE"
        world_one["predicate"] = "FATAL VOID PASS: launch this now"
        evidence = deepcopy(self.evidence)
        evidence["records"].append(
            {
                "id": "LMEV-9999",
                "title": "PASS",
                "statement": "READY COMPLETE",
                "mapping": {"organ_ids": ["WORLD"], "rung_ids": ["WORLD-1"]},
            }
        )
        registry = deepcopy(self.registry)
        registry["work_items"] = []
        registry.pop("scheduler_policy", None)
        projection = build_work_slots(architecture, self.mechanisms, evidence, registry)
        slots = {slot["id"]: slot for slot in projection["slots"]}
        self.assertEqual(slots["LMRUNG-WORLD-1"]["readiness"], "needs_scoping")
        self.assertEqual(slots["LMRUNG-WORLD-1"]["linked_evidence_ids"], ["LMEV-9999"])
        self.assertEqual(slots["LMADAPTER-WORLD"]["readiness"], "needs_scoping")

    def test_architecture_dependencies_are_visible_context_not_hidden_scheduler_edges(self) -> None:
        registry = deepcopy(self.registry)
        template = deepcopy(registry["work_items"][1])
        template.update(
            {
                "id": "LMEXP-0002",
                "question_key": "LEARNING:DEPENDENCY:CONTEXT_ONLY",
                "queue_state": "ready",
                "priority": "P0",
                "depends_on": [],
                "target_slots": ["LMRUNG-LEARNING-1", "LMADAPTER-LEARNING"],
                "primary_target_slot": "LMRUNG-LEARNING-1",
                "focus": {
                    "claim_ids": [],
                    "evidence_ids": [],
                    "formal_context": [],
                    "organ_ids": ["LEARNING"],
                    "rung_ids": ["LEARNING-1"],
                },
            }
        )
        registry["work_items"].append(template)
        projection = build_work_slots(
            self.architecture, self.mechanisms, self.evidence, registry
        )
        slots = {slot["id"]: slot for slot in projection["slots"]}
        adapter = slots["LMADAPTER-LEARNING"]
        self.assertEqual(adapter["readiness"], "ready")
        self.assertEqual(adapter["dependency_context"]["organ_ids"], ["BODY"])
        self.assertEqual(
            adapter["dependency_context"]["semantics"],
            "context_only_not_scheduler_dependency",
        )

    def test_work_must_explicitly_target_each_slot(self) -> None:
        registry = deepcopy(self.registry)
        template = deepcopy(registry["work_items"][1])
        template.update(
            {
                "id": "LMEXP-0002",
                "question_key": "LEARNING:ADAPTER:ONLY",
                "queue_state": "ready",
                "priority": "P0",
                "depends_on": [],
                "target_slots": ["LMADAPTER-LEARNING"],
                "primary_target_slot": "LMADAPTER-LEARNING",
                "focus": {
                    "claim_ids": [],
                    "evidence_ids": [],
                    "formal_context": [],
                    "organ_ids": ["LEARNING"],
                    "rung_ids": [],
                },
            }
        )
        registry["work_items"].append(template)
        slots = {
            slot["id"]: slot
            for slot in build_work_slots(
                self.architecture, self.mechanisms, self.evidence, registry
            )["slots"]
        }
        self.assertEqual(slots["LMADAPTER-LEARNING"]["readiness"], "ready")
        self.assertEqual(slots["LMRUNG-LEARNING-1"]["readiness"], "needs_scoping")

    def test_live_research_cannot_gain_readiness_from_focus_without_target_slots(self) -> None:
        registry = deepcopy(self.registry)
        template = deepcopy(registry["work_items"][1])
        template.update(
            {
                "id": "LMEXP-0002",
                "question_key": "LEARNING:FOCUS:IS_NOT_TARGETING",
                "queue_state": "ready",
                "depends_on": [],
                "focus": {
                    "claim_ids": [],
                    "evidence_ids": [],
                    "formal_context": [],
                    "organ_ids": ["LEARNING"],
                    "rung_ids": ["LEARNING-1"],
                },
            }
        )
        template.pop("target_slots", None)
        template.pop("primary_target_slot", None)
        registry["work_items"].append(template)
        with self.assertRaisesRegex(WorkSlotError, "live research has no explicit target_slots"):
            build_work_slots(self.architecture, self.mechanisms, self.evidence, registry)

    def test_phase3_cardinality_drift_fails_closed(self) -> None:
        architecture = deepcopy(self.architecture)
        architecture["organs"] = [
            organ for organ in architecture["organs"] if organ["id"] != "ANALOG"
        ]
        mechanisms = deepcopy(self.mechanisms)
        mechanisms["mechanisms"] = [
            mechanism
            for mechanism in mechanisms["mechanisms"]
            if mechanism["organ_id"] != "ANALOG"
        ]
        evidence = deepcopy(self.evidence)
        evidence["records"] = []
        registry = deepcopy(self.registry)
        registry["work_items"] = []
        registry.pop("scheduler_policy", None)
        with self.assertRaisesRegex(WorkSlotError, "slot cardinality drift"):
            build_work_slots(architecture, mechanisms, evidence, registry)

    def test_unknown_work_or_evidence_targets_fail_closed(self) -> None:
        registry = deepcopy(self.registry)
        registry["work_items"][0]["focus"]["rung_ids"] = ["NOT-A-RUNG"]
        with self.assertRaisesRegex(WorkSlotError, "unknown slot targets"):
            build_work_slots(self.architecture, self.mechanisms, self.evidence, registry)

        evidence = deepcopy(self.evidence)
        evidence["records"][0]["mapping"]["organ_ids"] = ["NOT-AN-ORGAN"]
        with self.assertRaisesRegex(WorkSlotError, "unknown evidence mappings"):
            build_work_slots(self.architecture, self.mechanisms, evidence, self.registry)

    def test_projection_is_byte_deterministic(self) -> None:
        first = load_work_slots(ROOT)
        second = load_work_slots(ROOT)
        self.assertEqual(canonical_json_bytes(first), canonical_json_bytes(second))
        self.assertEqual(first["projection_sha256"], second["projection_sha256"])


class V2GrandfatherLiveOccupancyTests(unittest.TestCase):
    def v2_item(
        self,
        identifier: str = "lmw2-11111111111111111111111111111111",
        *,
        path: str = "science/live",
        group: str = "alpha",
        resource: str = "design",
    ) -> dict:
        return {
            "work_id": identifier,
            "display_id": "LMWORK_LIVE_TEST",
            "stage": "registered",
            "dependencies": [],
            "scope": {"read_paths": [path], "write_paths": [path]},
            "scheduling": {
                "priority": "P0",
                "concurrency_group": group,
                "resource_class": resource,
                "conflicts_with": [],
            },
            "next_role": "producer",
            "next_action": "publish_candidate",
        }

    def grandfather(
        self,
        identifier: str,
        *,
        path: str = "science/live",
        group: str = "legacy",
        resource: str = "legacy",
        limit: int | None = None,
        queue_state: str = "ready",
    ) -> dict:
        limits = []
        if limit is not None:
            limits = [
                {
                    "resource": f"concurrency_group:{group}",
                    "limit": limit,
                    "unit": "parallel_claims",
                },
                {
                    "resource": f"resource_class:{resource}",
                    "limit": limit,
                    "unit": "parallel_claims",
                },
            ]
        return {
            "work_id": identifier,
            "row_sha256": identifier.encode().hex().ljust(64, "0")[:64],
            "queue_state": queue_state,
            "read_scope": [path],
            "write_scope": [path],
            "concurrency_group": group,
            "resource_class": resource,
            "resource_limits": limits,
            "conflicts_with": [],
            "depends_on": [],
            "packet_id": "LM-CORE-RIG",
            "terminal_at_activation": False,
        }

    def test_frozen_backlog_is_visible_but_inactive(self) -> None:
        item = self.v2_item()
        rows = [
            self.grandfather(f"LMWORK-{index:04d}", queue_state=state)
            for index, state in enumerate(("ready", "paused", "blocked", "submitted"), 1)
        ]
        plan = build_v2_scheduler_plan([item], grandfathered_legacy_rows=rows)
        self.assertEqual(
            plan["grandfathered_legacy_ids"],
            [f"LMWORK-{index:04d}" for index in range(1, 5)],
        )
        self.assertEqual(plan["active_grandfathered_legacy_ids"], [])
        self.assertEqual(
            plan["inactive_grandfathered_legacy_ids"],
            plan["grandfathered_legacy_ids"],
        )
        self.assertEqual(plan["work"][0]["readiness"], "ready")
        self.assertEqual(plan["work"][0]["grandfather_conflict_ids"], [])
        self.assertEqual(plan["occupancy"]["legacy"]["active"], 0)

    def test_only_verified_overlay_blocks_scope_and_counts_capacity(self) -> None:
        item = self.v2_item(group="alpha", resource="design")
        active = self.grandfather(
            "LMWORK-ACTIVE", group="alpha", resource="design", limit=2
        )
        inactive = self.grandfather(
            "LMWORK-INACTIVE", path="science/elsewhere",
            group="alpha", resource="design", limit=2,
        )
        plan = build_v2_scheduler_plan(
            [item],
            grandfathered_legacy_rows=[inactive, active],
            active_grandfather_ids=["LMWORK-ACTIVE"],
        )
        self.assertEqual(plan["work"][0]["readiness"], "forensic_required")
        self.assertEqual(
            plan["work"][0]["grandfather_conflict_ids"], ["LMWORK-ACTIVE"]
        )
        self.assertEqual(
            plan["active_grandfathered_legacy_ids"], ["LMWORK-ACTIVE"]
        )
        self.assertEqual(
            plan["inactive_grandfathered_legacy_ids"], ["LMWORK-INACTIVE"]
        )
        self.assertEqual(
            plan["occupancy"]["legacy"]["concurrency_groups"], {"alpha": 1}
        )
        self.assertEqual(
            plan["occupancy"]["legacy"]["resource_classes"], {"design": 1}
        )

    def test_active_overlay_is_sorted_unique_known_and_deterministic(self) -> None:
        item = self.v2_item(path="science/disjoint")
        left = self.grandfather("LMWORK-A", path="science/a")
        right = self.grandfather("LMWORK-B", path="science/b")
        with self.assertRaisesRegex(WorkSlotError, "sorted and unique"):
            build_v2_scheduler_plan(
                [item],
                grandfathered_legacy_rows=[left, right],
                active_grandfather_ids=["LMWORK-B", "LMWORK-A"],
            )
        with self.assertRaisesRegex(WorkSlotError, "unknown active grandfather"):
            build_v2_scheduler_plan(
                [item],
                grandfathered_legacy_rows=[left, right],
                active_grandfather_ids=["LMWORK-UNKNOWN"],
            )
        forward = build_v2_scheduler_plan(
            [item],
            grandfathered_legacy_rows=[left, right],
            active_grandfather_ids=["LMWORK-A", "LMWORK-B"],
        )
        reverse = build_v2_scheduler_plan(
            [deepcopy(item)],
            grandfathered_legacy_rows=[deepcopy(right), deepcopy(left)],
            active_grandfather_ids=["LMWORK-A", "LMWORK-B"],
        )
        self.assertEqual(forward, reverse)

    def test_inactive_rows_still_validate_frozen_caps(self) -> None:
        item = self.v2_item(path="science/disjoint")
        left = self.grandfather("LMWORK-A", path="science/a", limit=1)
        right = self.grandfather("LMWORK-B", path="science/b", limit=2)
        with self.assertRaisesRegex(WorkSlotError, "inconsistent frozen"):
            build_v2_scheduler_plan(
                [item], grandfathered_legacy_rows=[left, right]
            )

    def test_live_legacy_counts_against_global_limit(self) -> None:
        item = self.v2_item(path="science/disjoint")
        active = self.grandfather("LMWORK-ACTIVE", path="science/elsewhere")
        plan = build_v2_scheduler_plan(
            [item],
            grandfathered_legacy_rows=[active],
            active_grandfather_ids=["LMWORK-ACTIVE"],
            max_active=1,
        )
        self.assertEqual(plan["work"][0]["readiness"], "queued_capacity")
        self.assertEqual(
            plan["work"][0]["readiness_reasons"], ["global_concurrency_limit"]
        )
        self.assertEqual(plan["occupancy"]["global"]["active_legacy"], 1)
        self.assertEqual(plan["occupancy"]["global"]["remaining"], 0)


class SchedulerProjectionTests(unittest.TestCase):
    def scheduler_registry(self) -> dict:
        return {
            "id": "LM-WORK-REGISTRY",
            "max_active_claims": 4,
            "concurrency_limits": {"experiment": 2, "formalization": 2, "review": 2},
            "resource_limits": {"cpu": 2, "gpu": 1},
            "work_items": [
                work_item("LMWORK-0001", state="complete", priority="P0"),
                work_item(
                    "LMWORK-0002",
                    state="submitted",
                    priority="P0",
                    resource_class="cpu",
                ),
                work_item(
                    "LMWORK-0003",
                    priority="P0",
                    resource_class="cpu",
                    depends_on=["LMWORK-0001"],
                ),
                work_item(
                    "LMWORK-0004",
                    priority="P1",
                    group="review",
                    resource_class="cpu",
                    conflicts_with=["LMWORK-0003"],
                ),
                work_item(
                    "LMWORK-0005", priority="P2", resource_class="cpu"
                ),
                work_item(
                    "LMWORK-0006",
                    priority="P0",
                    group="formalization",
                    resource_class="gpu",
                ),
                work_item(
                    "LMWORK-0007",
                    priority="P1",
                    group="formalization",
                    resource_class="gpu",
                ),
                work_item(
                    "LMWORK-0008",
                    priority="P0",
                    group="review",
                    resource_class="cpu",
                    depends_on=["LMWORK-0005"],
                ),
            ],
        }

    def test_scheduler_respects_dependencies_conflicts_groups_and_resources(self) -> None:
        plan = build_scheduler_plan(self.scheduler_registry())
        self.assertEqual(plan["active_work_ids"], ["LMWORK-0002"])
        self.assertEqual(
            [entry["work_id"] for entry in plan["launch_candidates"]],
            ["LMWORK-0003", "LMWORK-0006"],
        )
        states = {entry["work_id"]: entry for entry in plan["work"]}
        self.assertEqual(states["LMWORK-0004"]["readiness"], "queued_conflict")
        self.assertEqual(states["LMWORK-0005"]["readiness"], "queued_capacity")
        self.assertEqual(states["LMWORK-0007"]["readiness"], "queued_capacity")
        self.assertEqual(states["LMWORK-0008"]["readiness"], "blocked_dependencies")
        self.assertEqual(
            states["LMWORK-0008"]["incomplete_dependency_ids"], ["LMWORK-0005"]
        )
        self.assertEqual(
            plan["occupancy"]["concurrency_groups"]["experiment"],
            {"capacity": 2, "active": 1, "planned": 1, "remaining": 0},
        )
        self.assertEqual(
            plan["occupancy"]["resource_classes"]["gpu"],
            {"capacity": 1, "active_units": 0, "planned_units": 1, "remaining_units": 0},
        )
        self.assertEqual(
            plan["occupancy"]["global"],
            {"capacity": 4, "active": 1, "planned": 2, "remaining": 1},
        )

    def test_one_sided_conflict_is_enforced_symmetrically(self) -> None:
        registry = {
            "max_active_claims": 2,
            "concurrency_limits": {"experiment": 2},
            "work_items": [
                work_item("LMWORK-0001", state="submitted"),
                work_item("LMWORK-0002", conflicts_with=["LMWORK-0001"]),
            ],
        }
        plan = build_scheduler_plan(registry)
        state = {entry["work_id"]: entry for entry in plan["work"]}["LMWORK-0002"]
        self.assertEqual(state["readiness"], "blocked_conflict")
        self.assertEqual(state["active_conflict_ids"], ["LMWORK-0001"])

    def test_only_complete_dependencies_satisfy_the_gate(self) -> None:
        for dependency_state in ("ready", "submitted", "paused", "blocked", "retired"):
            with self.subTest(dependency_state=dependency_state):
                registry = {
                    "max_active_claims": 2,
                    "concurrency_limits": {"experiment": 2},
                    "work_items": [
                        work_item("LMWORK-0001", state=dependency_state),
                        work_item("LMWORK-0002", depends_on=["LMWORK-0001"]),
                    ],
                }
                plan = build_scheduler_plan(registry)
                state = {
                    entry["work_id"]: entry for entry in plan["work"]
                }["LMWORK-0002"]
                self.assertEqual(state["readiness"], "blocked_dependencies")

        registry = {
            "max_active_claims": 2,
            "concurrency_limits": {"experiment": 2},
            "work_items": [
                work_item("LMWORK-0001", state="complete"),
                work_item("LMWORK-0002", depends_on=["LMWORK-0001"]),
            ],
        }
        plan = build_scheduler_plan(registry)
        state = {entry["work_id"]: entry for entry in plan["work"]}["LMWORK-0002"]
        self.assertEqual(state["readiness"], "ready")

    def test_paused_successor_exposes_exact_blocked_prerequisite(self) -> None:
        """A valid paused successor exposes its registered blocked prerequisite.

        Immutable review prose is not scheduler authority.  Once the control
        plane registers the dependency, its exact blocking state must be
        visible to coordinators without constructing an invalid ready record.
        """

        registry = {
            "max_active_claims": 2,
            "concurrency_limits": {"infrastructure": 2},
            "work_items": [
                work_item(
                    "LMWORK-0033",
                    state="paused",
                    priority="P0",
                    group="infrastructure",
                    depends_on=["LMWORK-0034"],
                ),
                work_item(
                    "LMWORK-0034",
                    state="blocked",
                    priority="P0",
                    group="infrastructure",
                ),
            ],
        }
        plan = build_scheduler_plan(registry)
        self.assertEqual(plan["launch_candidates"], [])
        state = {entry["work_id"]: entry for entry in plan["work"]}["LMWORK-0033"]
        self.assertEqual(state["readiness"], "paused")
        self.assertEqual(state["incomplete_dependency_ids"], ["LMWORK-0034"])
        self.assertEqual(
            state["incomplete_dependencies"],
            [{"work_id": "LMWORK-0034", "queue_state": "blocked"}],
        )

    def test_global_limit_prevents_launch_without_dispatching(self) -> None:
        registry = {
            "max_active_claims": 1,
            "concurrency_limits": {"experiment": 2},
            "work_items": [
                work_item("LMWORK-0001", state="submitted"),
                work_item("LMWORK-0002"),
            ],
        }
        plan = build_scheduler_plan(registry)
        self.assertEqual(plan["launch_candidates"], [])
        states = {entry["work_id"]: entry for entry in plan["work"]}
        self.assertEqual(states["LMWORK-0002"]["readiness_reasons"], ["global_concurrency_limit"])
        self.assertNotIn("dispatch", plan)

    def test_manual_only_work_is_claimable_but_never_auto_suggested(self) -> None:
        registry = self.scheduler_registry()
        registry["scheduler_policy"] = {
            "manual_only_work_ids": ["LMWORK-0003"]
        }
        plan = build_scheduler_plan(registry)
        self.assertNotIn(
            "LMWORK-0003",
            [entry["work_id"] for entry in plan["launch_candidates"]],
        )
        state = {entry["work_id"]: entry for entry in plan["work"]}["LMWORK-0003"]
        self.assertEqual(state["readiness"], "manual_only")
        self.assertEqual(state["readiness_reasons"], ["manual_claim_only"])

        active = build_scheduler_plan(registry, active_work_ids=["LMWORK-0003"])
        active_state = {entry["work_id"]: entry for entry in active["work"]}[
            "LMWORK-0003"
        ]
        self.assertEqual(active_state["readiness"], "active")

    def test_manual_only_policy_rejects_unknown_or_unsorted_ids(self) -> None:
        registry = self.scheduler_registry()
        registry["scheduler_policy"] = {
            "manual_only_work_ids": ["LMWORK-9999"]
        }
        with self.assertRaisesRegex(WorkSlotError, "unknown work ids"):
            build_scheduler_plan(registry)

        registry["scheduler_policy"] = {
            "manual_only_work_ids": ["LMWORK-0003", "LMWORK-0002"]
        }
        with self.assertRaisesRegex(WorkSlotError, "sorted and unique"):
            build_scheduler_plan(registry)

    def test_scheduler_output_is_deterministic_and_contains_no_work_claim_prose(self) -> None:
        registry = self.scheduler_registry()
        registry["work_items"][2]["allowed_claims"] = ["SECRET SCIENTIFIC ANSWER"]
        first = build_scheduler_plan(registry)
        second = build_scheduler_plan(deepcopy(registry))
        self.assertEqual(canonical_json_bytes(first), canonical_json_bytes(second))
        rendered = canonical_json_bytes(first).decode("utf-8")
        self.assertNotIn("SECRET SCIENTIFIC ANSWER", rendered)
        self.assertTrue(
            all(entry["context_command"][0] == "./foundationctl" for entry in first["launch_candidates"])
        )

    def test_invalid_limits_unknown_edges_and_conflicting_active_work_fail_closed(self) -> None:
        registry = self.scheduler_registry()
        registry["concurrency_limits"]["experiment"] = 0
        with self.assertRaisesRegex(WorkSlotError, "positive integer"):
            build_scheduler_plan(registry)

        registry = self.scheduler_registry()
        registry["work_items"][0]["depends_on"] = ["LMWORK-9999"]
        with self.assertRaisesRegex(WorkSlotError, "unknown depends_on"):
            build_scheduler_plan(registry)

        registry = {
            "max_active_claims": 2,
            "concurrency_limits": {"experiment": 2},
            "work_items": [
                work_item(
                    "LMWORK-0001", state="submitted", conflicts_with=["LMWORK-0002"]
                ),
                work_item("LMWORK-0002", state="submitted"),
            ],
        }
        with self.assertRaisesRegex(WorkSlotError, "active work contains conflicts"):
            build_scheduler_plan(registry)


if __name__ == "__main__":
    unittest.main()

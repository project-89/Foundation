from __future__ import annotations

import copy
import math
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))

from rig import (  # noqa: E402
    EVIDENCE_LEDGER_PATH,
    KeyedRNGFactory,
    LivingMindRig,
    OwnedState,
    OwnershipError,
    REGISTRY_PATH,
    ReadGrant,
    RigConfig,
    RigError,
    TruthAccessError,
    canonical_bytes,
    load_architecture,
    load_json,
    sha256_bytes,
    validate_evidence_ledger,
    validate_mechanism_registry,
    validate_record,
)


def simple_store(*, grants: tuple[ReadGrant, ...] = ()) -> OwnedState:
    return OwnedState(
        ("WORLD", "BODY", "MOUTH"),
        run_id="a" * 64,
        allowed_clocks={"C0", "C5"},
        organ_clocks={"WORLD": {"C5"}, "BODY": {"C0", "C5"}, "MOUTH": {"C5"}},
        read_grants=grants,
    )


def heartbeat(clock: str, episode: int = 0, nonce: int = 1) -> dict[str, object]:
    return {"episode": episode, "clock": clock, "nonce_u64": nonce}


def reseal_record(record: dict[str, object]) -> None:
    trace_core = {
        "run_id": record["run_id"],
        "architecture": record["architecture"],
        "config": record["config"],
        "implementation": record["implementation"],
        "state": record["state"],
        "read_grants": record["read_grants"],
        "events": record["events"],
    }
    record["trace_sha256"] = sha256_bytes(canonical_bytes(trace_core))
    envelope = {key: value for key, value in record.items() if key != "record_sha256"}
    record["record_sha256"] = sha256_bytes(canonical_bytes(envelope))


class CoreRigTests(unittest.TestCase):
    def test_registry_covers_architecture_exactly_and_ledger_is_empty(self) -> None:
        architecture, identity = load_architecture()
        validate_mechanism_registry(architecture, identity, load_json(REGISTRY_PATH))
        validate_evidence_ledger(load_json(EVIDENCE_LEDGER_PATH))
        self.assertEqual(len(architecture["organs"]), 18)
        self.assertEqual(
            sum(len(organ["experiment_ladder"]) for organ in architecture["organs"]),
            54,
        )

    def test_registry_status_and_evidence_forgery_fails_closed(self) -> None:
        architecture, identity = load_architecture()
        registry = load_json(REGISTRY_PATH)
        mutations = []
        for key, value in (
            ("implementation_status", "production_magic"),
            ("development_status", "demonstrated"),
            ("independent_validation", "passed"),
            ("integration_status", "validated"),
            ("counts_toward_gate", True),
            ("formal_nodes", ["Nonexistent.theorem"]),
            ("empirical_artifacts", ["/tmp/wish.json"]),
        ):
            mutated = copy.deepcopy(registry)
            mutated["mechanisms"][0][key] = value
            mutations.append(mutated)
        missing = copy.deepcopy(registry)
        missing["mechanisms"].pop()
        mutations.append(missing)
        unknown = copy.deepcopy(registry)
        unknown["mechanisms"][0]["unreviewed_claim"] = True
        mutations.append(unknown)
        for mutated in mutations:
            with self.subTest(mutated=mutated["mechanisms"][0].get("organ_id")):
                with self.assertRaises(RigError):
                    validate_mechanism_registry(architecture, identity, mutated)

    def test_architecture_provenance_forgery_fails_closed(self) -> None:
        architecture, identity = load_architecture()
        registry = load_json(REGISTRY_PATH)
        for key, value in (
            ("commit", "0" * 40),
            ("blob", "0" * 40),
            ("path", "program/architecture/not-real.json"),
        ):
            mutated = copy.deepcopy(registry)
            mutated["architecture"][key] = value
            with self.subTest(key=key), self.assertRaises(RigError):
                validate_mechanism_registry(architecture, identity, mutated)

    def test_nonempty_evidence_ledger_v1_fails_closed(self) -> None:
        ledger = load_json(EVIDENCE_LEDGER_PATH)
        ledger["records"] = [{"mechanism_id": "invented"}]
        with self.assertRaises(RigError):
            validate_evidence_ledger(ledger)

    def test_strict_json_rejects_duplicates_and_nonfinite_values(self) -> None:
        for value in (math.nan, math.inf, -math.inf, np.float64(math.nan)):
            with self.subTest(value=value), self.assertRaises(RigError):
                canonical_bytes({"nested": [value]})
        with self.assertRaises(RigError):
            canonical_bytes({1: "non-string-key"})
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.json"
            path.write_text('{"x": 1, "x": 2}', encoding="utf-8")
            with self.assertRaises(RigError):
                load_json(path)
            path.write_text('{"x": NaN}', encoding="utf-8")
            with self.assertRaises(RigError):
                load_json(path)

    def test_unimplemented_scientific_controls_reject(self) -> None:
        cases = (
            {"body_backend": "u1"},
            {"body_backend": "su2"},
            {"connection_mode": "curved"},
            {"retention_carrier": "holonomy"},
            {"teacher_enabled": True},
            {"oracle_enabled": True},
        )
        for values in cases:
            with self.subTest(values=values), self.assertRaisesRegex(RigError, "UNIMPLEMENTED_CONTROL"):
                RigConfig(root_seed=1, enabled_organs=("BODY",), **values).normalized(("BODY",))

    def test_keyed_rng_replays_and_separates_draw_roles(self) -> None:
        factory = KeyedRNGFactory(1729)
        args = ("BODY", "arm", 2, 1)
        kwargs = {"component": "C0", "operation": "heartbeat", "sample": 0}
        first_desc, first = factory.stream(*args, **kwargs)
        second_desc, second = factory.stream(*args, **kwargs)
        changed_desc, changed = factory.stream(
            *args, component="C0", operation="heartbeat", sample=1
        )
        self.assertEqual(first_desc, second_desc)
        self.assertEqual(
            first.integers(0, 2**63, size=8).tolist(),
            second.integers(0, 2**63, size=8).tolist(),
        )
        self.assertNotEqual(first_desc["stream_id"], changed_desc["stream_id"])
        self.assertNotEqual(
            KeyedRNGFactory(1729).stream(*args, **kwargs)[1].integers(0, 2**63, size=8).tolist(),
            changed.integers(0, 2**63, size=8).tolist(),
        )

    def test_enabling_language_does_not_perturb_nonlanguage_state(self) -> None:
        base = LivingMindRig(
            RigConfig(root_seed=3253, enabled_organs=("BODY", "RETENTION"), steps=3)
        ).run()
        expanded = LivingMindRig(
            RigConfig(root_seed=3253, enabled_organs=("BODY", "RETENTION", "LANGUAGE"), steps=3)
        ).run()
        def semantic_state(record: dict[str, object], organ: str) -> dict[str, object]:
            return {
                key: {
                    "value": cell["value"],
                    "value_sha256": cell["value_sha256"],
                    "version": cell["version"],
                }
                for key, cell in record["state"][organ].items()
            }

        self.assertEqual(semantic_state(base, "BODY"), semantic_state(expanded, "BODY"))
        self.assertEqual(
            semantic_state(base, "RETENTION"), semantic_state(expanded, "RETENTION")
        )

    def test_disabled_organs_do_not_write(self) -> None:
        record = LivingMindRig(
            RigConfig(root_seed=7919, enabled_organs=("BODY",), steps=1)
        ).run()
        self.assertTrue(record["state"]["BODY"])
        for organ, state in record["state"].items():
            if organ != "BODY":
                self.assertEqual(state, {}, organ)

    def test_adapter_port_exposes_no_state_enumerator_or_truth_key(self) -> None:
        store = simple_store()
        port = store.port("WORLD")
        for name in ("export", "state", "_state", "store", "truth"):
            self.assertFalse(hasattr(port, name), name)
        with self.assertRaises(AttributeError):
            port.organ_id = "MOUTH"
        self.assertEqual(port.organ_id, "WORLD")
        with self.assertRaises(RigError):
            port.write(key="truth", value={"answer": 1}, clock="C5", stream_id="world")
        self.assertEqual(store._audit_snapshot()["WORLD"], {})
        self.assertEqual(store._events_for_record(), [])

    def test_cross_organ_write_is_rejected(self) -> None:
        store = simple_store()
        with self.assertRaises(OwnershipError):
            store.write(
                actor="MOUTH",
                owner="BODY",
                key="heartbeat/C0",
                value=heartbeat("C0"),
                clock="C0",
                stream_id="none",
            )

    def test_failed_write_is_atomic(self) -> None:
        store = simple_store()
        before_state = store._audit_snapshot()
        before_events = store._events_for_record()
        failures = (
            {"clock": "C4", "value": heartbeat("C4")},
            {"clock": "C0", "value": {"episode": 0, "clock": "C0", "nonce_u64": math.nan}},
            {"clock": "C0", "value": {"wrong": "shape"}},
        )
        for failure in failures:
            with self.subTest(failure=failure), self.assertRaises(RigError):
                store.write(
                    actor="BODY",
                    owner="BODY",
                    key=f"heartbeat/{failure['clock']}",
                    value=failure["value"],
                    clock=failure["clock"],
                    stream_id="broken-scheduler",
                )
            self.assertEqual(store._audit_snapshot(), before_state)
            self.assertEqual(store._events_for_record(), before_events)

    def test_read_binds_exact_source_not_unrelated_previous_event(self) -> None:
        grant = ReadGrant("WORLD", "heartbeat/C5", "MOUTH", "C5")
        store = simple_store(grants=(grant,))
        store.port("WORLD").write(
            key="heartbeat/C5", value=heartbeat("C5", nonce=11), clock="C5", stream_id="world"
        )
        world_write = store._events_for_record()[-1]["event_id"]
        store.port("BODY").write(
            key="heartbeat/C5", value=heartbeat("C5", nonce=22), clock="C5", stream_id="body"
        )
        unrelated = store._events_for_record()[-1]["event_id"]
        observation = store.port("MOUTH").read(owner="WORLD", key="heartbeat/C5", clock="C5")
        event = store._events_for_record()[-1]
        self.assertEqual(event["sequence_parent"], unrelated)
        self.assertEqual(event["data_parents"], [{"role": "source", "write_event_id": world_write}])
        self.assertEqual(event["payload"]["source_write_event_id"], world_write)
        self.assertEqual(event["payload"]["version"], 1)
        self.assertEqual(event["payload"]["value"], observation.value)
        self.assertEqual(event["payload"]["value_sha256"], sha256_bytes(canonical_bytes(observation.value)))

    def test_grants_are_exact_and_immutable(self) -> None:
        grant = ReadGrant("WORLD", "heartbeat/C5", "MOUTH", "C5")
        store = simple_store(grants=(grant,))
        store.port("WORLD").write(
            key="heartbeat/C5", value=heartbeat("C5"), clock="C5", stream_id="world"
        )
        with self.assertRaises(TruthAccessError):
            store.port("BODY").read(owner="WORLD", key="heartbeat/C5", clock="C5")
        self.assertFalse(hasattr(store, "grant_read"))

    def test_read_values_are_copies_and_overwrite_lineage_is_preserved(self) -> None:
        store = simple_store()
        port = store.port("BODY")
        port.write(key="heartbeat/C0", value=heartbeat("C0", nonce=1), clock="C0", stream_id="one")
        first = store._audit_snapshot()["BODY"]["heartbeat/C0"]
        observation = port.read(owner="BODY", key="heartbeat/C0", clock="C0")
        observation.value["nonce_u64"] = 999
        self.assertEqual(store._audit_snapshot()["BODY"]["heartbeat/C0"]["value"]["nonce_u64"], 1)
        port.write(key="heartbeat/C0", value=heartbeat("C0", nonce=2), clock="C0", stream_id="two")
        second = store._audit_snapshot()["BODY"]["heartbeat/C0"]
        self.assertEqual(second["version"], 2)
        self.assertEqual(second["previous_write_event_id"], first["write_event_id"])

    def test_foreign_read_receipt_is_rejected_without_mutation(self) -> None:
        store = simple_store()
        port = store.port("BODY")
        port.write(key="heartbeat/C0", value=heartbeat("C0"), clock="C0", stream_id="one")
        receipt = port.read(owner="BODY", key="heartbeat/C0", clock="C0").receipt
        forged = copy.copy(receipt)
        object.__setattr__(forged, "run_id", "b" * 64)
        before = (store._audit_snapshot(), store._events_for_record())
        with self.assertRaises(RigError):
            port.write(
                key="heartbeat/C0",
                value=heartbeat("C0", nonce=2),
                clock="C0",
                stream_id="two",
                data_receipts={"input": forged},
            )
        self.assertEqual((store._audit_snapshot(), store._events_for_record()), before)

    def test_record_replay_and_hash_mutants_fail(self) -> None:
        record = LivingMindRig(
            RigConfig(root_seed=104729, enabled_organs=("BODY", "RETENTION"), steps=2)
        ).run()
        validate_record(record)
        mutations = []
        state_mutant = copy.deepcopy(record)
        state_mutant["state"]["BODY"]["heartbeat/C0"]["value"]["nonce_u64"] ^= 1
        mutations.append(state_mutant)
        event_mutant = copy.deepcopy(record)
        event_mutant["events"][1]["sequence_parent"] = "0" * 64
        mutations.append(event_mutant)
        digest_mutant = copy.deepcopy(record)
        digest_mutant["events"][0]["payload"]["value_sha256"] = "0" * 64
        mutations.append(digest_mutant)
        for mutated in mutations:
            with self.assertRaises(RigError):
                validate_record(mutated)

    def test_record_labels_are_fixed_even_after_resealing(self) -> None:
        record = LivingMindRig(RigConfig(root_seed=7, enabled_organs=("BODY",))).run()
        mutations = []
        for key, value in (
            ("authority", "kernel_proven_capability_credit"),
            ("kind", "adjudicated_science_result"),
            ("schema_version", 999),
        ):
            mutant = copy.deepcopy(record)
            mutant[key] = value
            reseal_record(mutant)
            mutations.append(mutant)
        extra = copy.deepcopy(record)
        extra["verdict"] = "PASS"
        reseal_record(extra)
        mutations.append(extra)
        for mutant in mutations:
            with self.assertRaises(RigError):
                validate_record(mutant)

    def test_run_identity_and_executable_binding_reject_resealed_drift(self) -> None:
        record = LivingMindRig(RigConfig(root_seed=8, enabled_organs=("BODY",))).run()
        self.assertEqual(
            record["implementation"]["rig_sha256"],
            sha256_bytes((HERE / "rig.py").read_bytes()),
        )
        config_drift = copy.deepcopy(record)
        config_drift["config"]["enabled_organs"] = ["BODY", "WORLD"]
        reseal_record(config_drift)
        with self.assertRaises(RigError):
            validate_record(config_drift)
        implementation_drift = copy.deepcopy(record)
        implementation_drift["implementation"]["adapter_generation"] = "wishful_v9"
        reseal_record(implementation_drift)
        with self.assertRaises(RigError):
            validate_record(implementation_drift)

    def test_replay_rejects_resealed_unregistered_state(self) -> None:
        record = LivingMindRig(RigConfig(root_seed=9, enabled_organs=("BODY",))).run()
        mutant = copy.deepcopy(record)
        mutant["state"]["BODY"]["truth"] = {
            "value": {"answer": 42},
            "value_sha256": sha256_bytes(canonical_bytes({"answer": 42})),
            "version": 1,
            "write_event_id": "0" * 64,
            "previous_write_event_id": None,
        }
        reseal_record(mutant)
        with self.assertRaises(RigError):
            validate_record(mutant)

    def test_replay_rejects_resealed_cross_organ_read_without_grant(self) -> None:
        record = LivingMindRig(
            RigConfig(root_seed=10, enabled_organs=("WORLD", "BODY", "MOUTH"))
        ).run()
        mutant = copy.deepcopy(record)
        cell = mutant["state"]["WORLD"]["heartbeat/C5"]
        core = {
            "schema_version": 1,
            "run_id": mutant["run_id"],
            "index": len(mutant["events"]),
            "kind": "state_read",
            "clock": "C5",
            "organ": "MOUTH",
            "state_key": "WORLD.heartbeat/C5",
            "sequence_parent": mutant["events"][-1]["event_id"],
            "state_parent": None,
            "data_parents": [{"role": "source", "write_event_id": cell["write_event_id"]}],
            "payload": {
                "owner": "WORLD",
                "key": "heartbeat/C5",
                "value": cell["value"],
                "value_sha256": cell["value_sha256"],
                "version": cell["version"],
                "source_write_event_id": cell["write_event_id"],
            },
        }
        mutant["events"].append({**core, "event_id": sha256_bytes(canonical_bytes(core))})
        reseal_record(mutant)
        with self.assertRaises(RigError):
            validate_record(mutant)

    def test_replay_rejects_resealed_event_schema_extension(self) -> None:
        record = LivingMindRig(RigConfig(root_seed=11, enabled_organs=("BODY",))).run()
        mutant = copy.deepcopy(record)
        event = mutant["events"][-1]
        old_id = event["event_id"]
        event["verdict"] = "PASS"
        core = {key: value for key, value in event.items() if key != "event_id"}
        event["event_id"] = sha256_bytes(canonical_bytes(core))
        state_key = event["state_key"]
        self.assertEqual(mutant["state"]["BODY"][state_key]["write_event_id"], old_id)
        mutant["state"]["BODY"][state_key]["write_event_id"] = event["event_id"]
        reseal_record(mutant)
        with self.assertRaises(RigError):
            validate_record(mutant)

    def test_record_hash_and_run_identity_are_reproducible(self) -> None:
        config = RigConfig(root_seed=42, enabled_organs=("BODY",), steps=2)
        first = LivingMindRig(config).run()
        second = LivingMindRig(config).run()
        self.assertEqual(first, second)
        envelope = {key: value for key, value in first.items() if key != "record_sha256"}
        self.assertEqual(first["record_sha256"], sha256_bytes(canonical_bytes(envelope)))
        self.assertTrue(all(event["run_id"] == first["run_id"] for event in first["events"]))

    def test_unknown_organ_fails_closed(self) -> None:
        with self.assertRaises(RigError):
            LivingMindRig(RigConfig(root_seed=1, enabled_organs=("GOBLIN",)))


if __name__ == "__main__":
    unittest.main()

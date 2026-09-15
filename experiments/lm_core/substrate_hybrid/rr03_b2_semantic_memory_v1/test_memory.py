from copy import deepcopy
from dataclasses import replace
import math
import struct
import unittest

from . import schema as S
from .memory import Memory, Tapes, costs, features, embedding, tokens
from .test_semantics import fixture
from experiments.lm_core.substrate_hybrid.rr03_b1_controller_world_v1 import controller as C
from experiments.lm_core.substrate_hybrid.sh06 import runtime as R
from experiments.lm_core.substrate_hybrid.reliable_readout_v1 import mechanism as M

LOW = bytes((0, 0, 0)) * R.STEPS
HIGH = bytes((0, 255, 255)) * R.STEPS
MID = bytes((0, 0, 128)) * R.STEPS
UP = LOW * R.TRIALS + HIGH * R.TRIALS


class FixedTapes:
    """Planted extreme tapes, NOT a fresh-law learning demonstration."""
    def __init__(self, decisions=None):
        self.decisions = iter(decisions) if decisions is not None else None

    def read(self):
        if self.decisions is None:
            return MID * M.SAMPLES
        return (HIGH if next(self.decisions) else LOW) * M.SAMPLES

    def training(self, support):
        return ((UP,) * support,) * C.MAX_ROUNDS


def bank_fixture(learning=True, slots=1):
    schema = S.Schema(("blue",), (), ("parcel",), ())
    return Memory(S.config("bank", schema, dimension=1, support=1,
                           history_slots=slots, learning=learning))


class RecordMemoryTests(unittest.TestCase):
    def test_current_history_revision_tombstones_and_restore_all_record_arms(self):
        for kind in ("kv", "retrieval", "attention"):
            with self.subTest(kind=kind):
                memory = Memory(S.config(kind, fixture()))
                key = S.Key("alice", "at")
                memory.observe(key, "blue", 1)
                memory.observe(key, "red", 2)
                memory = Memory.restore(memory.checkpoint())
                self.assertEqual(memory.read(key), "red")
                self.assertEqual(memory.read(key, 1), "blue")
                self.assertIsNone(memory.read(S.Key("bob", "at")))
                memory.observe(key, None, 3)
                self.assertIsNone(memory.read(key))
                self.assertEqual(memory.read(key, 2), "red")

    def test_exact_paid_budget_and_update_aware_eviction(self):
        for kind in ("kv", "retrieval", "attention"):
            config = S.config(kind, fixture(), byte_budget=512)
            # Config includes its numeric budget; use a three-digit fixed point.
            header_size = len(Memory(config)._header())
            config["byte_budget"] = header_size + 6 + 16
            memory = Memory(config)
            self.assertEqual(memory.capacity, 2)
            alice, bob = S.Key("alice", "at"), S.Key("bob", "at")
            memory.observe(alice, "blue", 1)
            memory.observe(bob, "green", 2)
            audit = costs()
            memory.observe(alice, "red", 3, audit=audit)
            self.assertEqual(len(memory.checkpoint()), config["byte_budget"])
            self.assertEqual(audit["record_evictions"], 1)
            self.assertEqual(memory.read(bob), "green")
            self.assertEqual(memory.read(alice), "red")
            self.assertIsNone(memory.read(alice, 1))
            memory.observe(S.Key("parcel", "at"), "blue", 4)
            self.assertIsNone(memory.read(bob))

    def test_attention_and_lexical_paths_are_not_dictionary_aliases(self):
        schema = fixture()
        for kind, counter in (("attention", "attention_slots"), ("retrieval", "lexical_scores")):
            memory = Memory(S.config(kind, schema))
            memory.observe(S.Key("alice", "at"), "red", 1)
            memory.observe(S.Key("blue", "open", "green"), True, 2)
            memory.observe(S.Key("green", "open", "blue"), False, 3)
            audit = costs()
            self.assertIs(memory.read(S.Key("blue", "open", "green"), audit=audit), True)
            self.assertIs(memory.read(S.Key("green", "open", "blue")), False)
            self.assertEqual(audit[counter], 3)
            self.assertEqual(audit["endpoint_samples"], 0)
        self.assertNotEqual(tokens(schema.keys[3]), tokens(schema.keys[4]))
        self.assertAlmostEqual(sum(x*x for x in embedding(schema.keys[0])), 1)

    def test_corrupt_payload_canonical_config_and_extra_bytes_rejected(self):
        memory = Memory(S.config("kv", fixture()))
        memory.observe(S.Key("alice", "at"), "blue", 1)
        raw = memory.checkpoint()
        for bad in (raw + b"x", raw[:-1], b"BAD" + raw[3:], raw[:-2] + b"\x00\x07",
                    raw[:6] + (len(raw) * 2).to_bytes(4, "big") + raw[10:]):
            with self.assertRaises(ValueError):
                Memory.restore(bad)

    def test_disabled_arms_empty_and_invalid_observation_do_not_persist(self):
        for kind in ("kv", "retrieval", "attention", "recurrent", "empty"):
            options = {"dimension": 32, "history_slots": 2} if kind == "recurrent" else {}
            memory = Memory(S.config(kind, fixture(), learning=False, **options))
            before = memory.checkpoint()
            audit = costs()
            memory.observe(S.Key("alice", "at"), "red", 1, audit=audit)
            self.assertEqual(memory.checkpoint(), before)
            self.assertIsNone(memory.read(S.Key("alice", "at")))
            self.assertEqual(audit["endpoint_samples"], 0)
        memory = Memory(S.config("kv", fixture()))
        memory.observe(S.Key("alice", "at"), "blue", 1)
        before = memory.checkpoint()
        for value, time in ((True, 2), ("red", 1), ("red", True)):
            with self.assertRaises(ValueError):
                memory.observe(S.Key("alice", "at"), value, time)
            self.assertEqual(memory.checkpoint(), before)


class RecurrentTests(unittest.TestCase):
    def test_literal_delta_update_and_historical_read(self):
        memory = Memory(S.config("recurrent", fixture(), dimension=32, history_slots=2))
        key = S.Key("alice", "at")
        code = memory.schema.encode(key, "red")
        expected = deepcopy(memory.weights)
        for address in (memory.schema.index(key), len(memory.schema.keys)):
            feature = features(address, 32)
            for bit, row in enumerate(expected):
                target = 1 if code & (1 << bit) else -1
                error = target - math.fsum(w*x for w, x in zip(row, feature))
                expected[bit] = [max(-8.0, min(8.0, w + error*x/32)) or 0.0 for w, x in zip(row, feature)]
        audit = costs()
        memory.observe(key, "red", 1, audit=audit)
        self.assertEqual(memory.weights, expected)
        self.assertEqual(audit["recurrent_updates"], 2 * memory.schema.bits)
        self.assertEqual(memory.read(key, 1), "red")
        restored = Memory.restore(memory.checkpoint())
        self.assertEqual(restored.weights, expected)
        self.assertEqual(restored.read(key, 2), "red")

    def test_ring_eviction_current_selector_and_invalid_value_codes(self):
        memory = Memory(S.config("recurrent", fixture(), dimension=32, history_slots=1))
        alice, bob = S.Key("alice", "at"), S.Key("bob", "at")
        memory.observe(alice, "blue", 1)
        memory.observe(bob, "red", 2)
        self.assertIsNone(memory.read(alice, 1))
        self.assertIsNone(memory.read(alice, 10))  # absolute selector never uses current channel
        feature = features(memory.schema.index(alice), 32)
        # Planted wrong-relation boolean code, not a learning result.
        memory.weights = [[(1 if bit == 0 else -1)*x/32 for x in feature]
                          for bit in range(memory.schema.bits)]
        self.assertIsNone(memory.read(alice))

    def test_nonfinite_padding_ring_and_budget_corruption(self):
        memory = Memory(S.config("recurrent", fixture(), dimension=32, history_slots=2))
        memory.observe(S.Key("alice", "at"), "red", 1)
        raw = memory.checkpoint()
        for number in (float("nan"), float("inf"), -0.0, 9.0):
            with self.assertRaises(ValueError):
                Memory.restore(raw[:-8] + struct.pack(">d", number))
        end = len(memory._header())
        with self.assertRaises(ValueError):
            Memory.restore(raw[:end + 4] + b"\x00\x00" + raw[end + 6:])
        with self.assertRaises(ValueError):
            Memory(S.config("recurrent", fixture(), byte_budget=300, dimension=4096, history_slots=2))


class BankCompositionTests(unittest.TestCase):
    def test_actual_sampled_decoder_planted_codes_and_paid_schema(self):
        memory = bank_fixture()
        memory.bank = replace(memory.bank, seen=bytes([15]))
        key = S.Key("parcel", "at")
        audit = costs()
        self.assertEqual(memory.read(key, tapes=FixedTapes([True, True]), audit=audit), "blue")
        self.assertEqual(audit["endpoint_samples"], 2 * M.SAMPLES)
        self.assertIsNone(memory.read(key, tapes=FixedTapes([True, False])))
        self.assertIsNone(memory.read(key, tapes=FixedTapes([False, False])))
        unseen = bank_fixture()
        self.assertIsNone(unseen.read(key, tapes=FixedTapes([True, True])))

    def test_literal_b1_write_composition_and_restore(self):
        memory = bank_fixture()
        expected = memory.bank
        provider = FixedTapes()
        totals = costs()
        for address in (0, len(memory.schema.keys)):
            for bit in range(memory.schema.bits):
                result = C.observe(expected, address * memory.schema.bits + bit, True,
                                   provider.read(), provider.training(1))
                expected = result.state
                for field in ("endpoint_samples", "provided_training_bytes", "used_training_bytes",
                              "proposals", "admitted_proposals", "saturations", "changed_coordinates"):
                    totals[field] += getattr(result, field)
        audit = costs()
        memory.observe(S.Key("parcel", "at"), "blue", 1, tapes=FixedTapes(), audit=audit)
        self.assertEqual(memory.bank, expected)
        for field in totals:
            if field != "observations":
                self.assertEqual(audit[field], totals[field], field)
        restored = Memory.restore(memory.checkpoint())
        self.assertEqual(restored.bank, expected)
        self.assertEqual(restored.slots, [(0, 1)])
        self.assertEqual(restored.checkpoint(), memory.checkpoint())

    def test_disabled_proposals_are_real_and_late_tape_failure_rolls_back(self):
        memory = bank_fixture(learning=False)
        before = memory.checkpoint()
        audit = costs()
        memory.observe(S.Key("parcel", "at"), "blue", 1, tapes=FixedTapes(), audit=audit)
        self.assertEqual(memory.checkpoint(), before)
        self.assertGreater(audit["proposals"], 0)
        self.assertGreater(audit["used_training_bytes"], 0)
        self.assertEqual(audit["changed_coordinates"], 0)

        class LateFailure(FixedTapes):
            calls = 0

            def training(self, support):
                self.calls += 1
                if self.calls == 3:
                    return ((b"bad",),) * 8
                return super().training(support)

        enabled = bank_fixture()
        before = enabled.checkpoint()
        with self.assertRaises(ValueError):
            enabled.observe(S.Key("parcel", "at"), "blue", 1, tapes=LateFailure())
        self.assertEqual(enabled.checkpoint(), before)

    def test_prg_is_audit_only_and_correctly_shaped(self):
        tapes = Tapes()
        self.assertIsNone(tapes.audit()["nonce"])
        first, second = tapes.read(), tapes.read()
        R.checked_tape(first, M.TAPE_BYTES)
        R.checked_tape(second, M.TAPE_BYTES)
        self.assertNotEqual(first, second)
        self.assertEqual(tapes.audit()["bytes"], 2 * M.TAPE_BYTES)
        self.assertEqual(tapes.audit()["tapes"], 2)
        self.assertEqual(len(tapes.audit()["nonce"]), 64)


if __name__ == "__main__":
    unittest.main()

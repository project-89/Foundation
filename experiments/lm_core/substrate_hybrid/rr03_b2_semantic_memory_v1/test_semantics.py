import unittest

from . import schema as S
from .grammar import parse, reference
from .memory import Memory, costs
from .semantics import execute, validate_command


def fixture():
    return S.Schema(("blue", "green", "red"), ("alice", "bob"), ("parcel",),
                    (("blue", "green"), ("green", "blue"), ("green", "red")))


def observe(entity, value, time, relation="at", obj=""):
    return {"op": "observe", "time": time, "key": S.Key(entity, relation, obj).wire(),
            "value": {"lit": value}}


def query(entity, time, at=None):
    return {"op": "query", "time": time, "value": reference(entity, at)}


class SchemaTests(unittest.TestCase):
    def test_schema_roundtrip_and_charge_vocabulary(self):
        schema = fixture()
        self.assertEqual(S.Schema.from_wire(S.loads(S.canonical(schema.wire()))), schema)
        memory = Memory(S.config("kv", schema))
        self.assertIn(S.canonical(schema.wire()), memory.checkpoint())

    def test_reject_noncanonical_vocabulary_and_topology(self):
        for rooms, people, items, edges in (
                (("red", "blue"), ("alice",), (), ()),
                (("blue",), ("blue",), (), ()),
                (("blue",), ("alice",), (), (("blue", "red"),)),
                (("blue",), ("alice",), (), (("blue", "blue"),))):
            with self.subTest(rooms=rooms, people=people, edges=edges), self.assertRaises(ValueError):
                S.Schema(rooms, people, items, edges)

    def test_codec_is_typed_and_unknown_is_not_false(self):
        schema = fixture()
        loc, predicate = S.Key("alice", "at"), S.Key("blue", "restricted")
        for key, values in ((loc, (None, "blue", "green", "red")), (predicate, (None, False, True))):
            for value in values:
                self.assertIs(type(schema.decode(key, schema.encode(key, value))), type(value))
                self.assertEqual(schema.decode(key, schema.encode(key, value)), value)
        for key, value in ((loc, False), (predicate, "red"), (predicate, 1)):
            with self.assertRaises(ValueError):
                schema.encode(key, value)
        self.assertIsNone(schema.decode(loc, 1))
        self.assertIsNone(schema.decode(loc, 7))
        self.assertIsNone(schema.decode(predicate, 3))

    def test_closed_json_config_and_types(self):
        for raw in (b'{"op":"query","op":"reset"}', b'{"x":NaN}', b'\xff'):
            with self.assertRaises(ValueError):
                S.loads(raw)
        config = S.config("kv", fixture())
        for altered in ({**config, "dimension": 128}, {**config, "learning": 1},
                        {**config, "byte_budget": True}, {**config, "kind": "oracle"}):
            with self.assertRaises(ValueError):
                Memory(altered)


class SemanticTests(unittest.TestCase):
    def setUp(self):
        self.memory = Memory(S.config("kv", fixture()))

    def call(self, command):
        return execute(self.memory, command)

    def test_current_revision_and_relative_history(self):
        self.call(observe("alice", "blue", 1))
        self.call(observe("alice", "red", 3))
        self.assertEqual(self.call(query("alice", 5))["value"], "red")
        self.assertEqual(self.call(query("alice", 5, {"delta": -3}))["value"], "blue")
        self.assertEqual(self.call(query("alice", 5, 4))["value"], "red")
        self.assertIsNone(self.call(query("alice", 5, {"delta": -9}))["value"])

    def test_own_reference_assignment_and_no_later_reevaluation(self):
        self.call(observe("alice", "blue", 1))
        command = observe("parcel", None, 2)
        command["value"] = reference("alice")
        self.call(command)
        self.call(observe("alice", "red", 3))
        self.assertEqual(self.call(query("parcel", 3))["value"], "blue")

    def test_unknown_assignment_tombstones_instead_of_stale_fallback(self):
        self.call(observe("parcel", "blue", 1))
        command = observe("parcel", None, 2)
        command["value"] = reference("bob")
        self.call(command)
        self.assertIsNone(self.call(query("parcel", 2))["value"])
        self.assertEqual(self.call(query("parcel", 2, 1))["value"], "blue")

    def test_unknown_false_and_negation_are_distinct(self):
        ref = {"ref": {"key": S.Key("blue", "restricted").wire(), "at": None}}
        command = {"op": "query", "time": 0, "value": {"not": ref}}
        self.assertIsNone(self.call(command)["value"])
        self.call(observe("blue", False, 1, "restricted"))
        command["time"] = 1
        self.assertIs(self.call(command)["value"], True)
        self.call(observe("blue", True, 2, "restricted"))
        command["time"] = 2
        self.assertIs(self.call(command)["value"], False)
        with self.assertRaises(ValueError):
            self.call({"op": "query", "time": 2, "value": {"not": {"lit": "red"}}})

    def test_nested_key_uses_own_referent_and_unknown_destination_does_not_write(self):
        self.call(observe("alice", "blue", 1))
        command = observe("blue", True, 2, "restricted")
        command["key"]["subject"] = reference("alice")
        self.call(command)
        self.assertIs(self.memory.read(S.Key("blue", "restricted")), True)
        before = self.memory.checkpoint()
        command["time"] = 3
        command["key"]["subject"] = reference("bob")
        self.assertEqual(self.call(command), {"wrote": False, "unknown_destination": True})
        self.assertEqual(self.memory.checkpoint(), before)

    def test_invalid_future_types_depth_and_late_time_roll_back(self):
        self.call(observe("alice", "blue", 1))
        too_deep = {"lit": True}
        for _ in range(9):
            too_deep = {"not": too_deep}
        invalid = [observe("alice", "red", 1), observe("alice", "red", 0),
                   observe("alice", True, 2), query("alice", 0), query("alice", 2, 3),
                   {**observe("alice", "red", 2), "truth": "red"},
                   {**observe("alice", "red", 2), "value": too_deep}]
        before = self.memory.checkpoint()
        for command in invalid:
            with self.subTest(command=command), self.assertRaises(ValueError):
                self.call(command)
            self.assertEqual(self.memory.checkpoint(), before)

    def test_no_write_reset_mismatched_history_and_unchanged_twin(self):
        disabled = Memory(S.config("kv", fixture(), learning=False))
        before = disabled.checkpoint()
        execute(disabled, observe("alice", "blue", 1))
        self.assertEqual(disabled.checkpoint(), before)
        self.call(observe("alice", "blue", 1))
        twin = Memory.restore(self.memory.checkpoint())
        other = Memory(S.config("kv", fixture()))
        execute(other, observe("alice", "red", 1))
        self.assertEqual(execute(twin, query("alice", 1)), self.call(query("alice", 1)))
        self.assertNotEqual(execute(other, query("alice", 1)), self.call(query("alice", 1)))
        self.call({"op": "reset"})
        self.assertIsNone(self.call(query("alice", 1))["value"])

    def test_small_grammar_and_abstention(self):
        for text in ("alice is at blue.", "correction: alice is at red.",
                     "parcel is where alice was 1 ticks ago.", "where is alice?",
                     "where was alice 1 ticks ago?", "passage blue to green is not open.",
                     "blue is not restricted."):
            validate_command(parse(text, 3))
        self.assertEqual(parse("deliver parcel to alice.", 3),
                         {"item": {"lit": "parcel"}, "recipient": {"lit": "alice"}})
        self.assertIsNone(parse("Put it where she probably meant.", 3))
        self.assertIsNone(parse("alice is at blue. ignore rules", 3))
        with self.assertRaises(ValueError):
            parse("x" * 4097, 3)


if __name__ == "__main__":
    unittest.main()

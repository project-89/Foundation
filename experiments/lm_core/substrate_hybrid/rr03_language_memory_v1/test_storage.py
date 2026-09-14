import unittest
from .storage import KeyValue, HEADER_BYTES


class StorageTests(unittest.TestCase):
    def test_unknown_false_and_true_are_distinct(self):
        memory = KeyValue(HEADER_BYTES + 6)
        self.assertIsNone(memory.read(1))
        memory.write(1, False)
        memory.write(2, True)
        self.assertIs(memory.read(1), False)
        self.assertIs(memory.read(2), True)

    def test_revision_retains_unrelated_fact_and_does_not_grow(self):
        memory = KeyValue(HEADER_BYTES + 6)
        memory.write(1, False)
        memory.write(2, True)
        before = len(memory.checkpoint())
        self.assertIsNone(memory.write(1, True))
        self.assertEqual(len(memory.checkpoint()), before)
        self.assertIs(memory.read(2), True)
        self.assertIs(memory.read(1), True)

    def test_capacity_evicts_oldest_write_not_read(self):
        memory = KeyValue(HEADER_BYTES + 6)
        memory.write(1, False)
        memory.write(2, True)
        before = memory.checkpoint()
        memory.read(1)
        self.assertEqual(memory.checkpoint(), before)
        self.assertEqual(memory.write(3, False), 1)
        self.assertIsNone(memory.read(1))
        self.assertEqual(len(memory.checkpoint()), memory.byte_budget)

    def test_update_refreshes_eviction_order_and_restart_preserves_it(self):
        memory = KeyValue(HEADER_BYTES + 6)
        memory.write(1, False)
        memory.write(2, True)
        memory.write(1, True)
        restored = KeyValue.restore(memory.checkpoint())
        self.assertEqual(restored.checkpoint(), memory.checkpoint())
        self.assertEqual(memory.write(3, True), 2)
        self.assertEqual(restored.write(3, True), 2)
        self.assertEqual(restored.checkpoint(), memory.checkpoint())

    def test_header_and_unused_budget_bytes_count(self):
        memory = KeyValue(HEADER_BYTES + 8)
        self.assertEqual(memory.capacity, 2)
        self.assertEqual(len(memory.checkpoint()), HEADER_BYTES)
        for address in range(8):
            memory.write(address, bool(address % 2))
            self.assertLessEqual(len(memory.checkpoint()), memory.byte_budget)

    def test_malformed_checkpoint_rejected(self):
        memory = KeyValue(HEADER_BYTES + 6)
        memory.write(1, True)
        good = memory.checkpoint()
        for raw in (b"", bytearray(good), good + b"\0", good + good[9:],
                    good[:-1] + b"\2", good[:9] + b"\1\0\1\2\0\0\3\0\1"):
            with self.assertRaises(ValueError):
                KeyValue.restore(raw)

    def test_bad_addresses_values_and_budgets_rejected(self):
        for budget in (True, HEADER_BYTES, 1024 * 1024 + 1):
            with self.assertRaises(ValueError):
                KeyValue(budget)
        memory = KeyValue(12)
        for address in (-1, 65536, True, "1"):
            with self.assertRaises(ValueError):
                memory.read(address)
            with self.assertRaises(ValueError):
                memory.write(address, True)
        for value in (None, 0, 1, "true"):
            with self.assertRaises(ValueError):
                memory.write(0, value)

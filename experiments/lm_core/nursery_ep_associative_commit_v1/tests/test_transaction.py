from __future__ import annotations

import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("nursery_ep_transaction", HERE / "transaction.py")
assert SPEC is not None and SPEC.loader is not None
transaction = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = transaction
SPEC.loader.exec_module(transaction)


class TransactionTests(unittest.TestCase):
    def test_abort_commit_restart_scope_and_single_owner(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "store"
            store = transaction.CheckpointStore(root, experiment_id="test", lineage_id="lineage")
            initial = store.initialize()
            ticket = store.begin(owner="owner-a", address="A")
            with self.assertRaises(transaction.TransactionError):
                store.begin(owner="owner-b", address="B")
            self.assertEqual(store.abort(ticket, reason="injected"), initial)
            self.assertEqual(store.durable_fingerprint()["checkpoint_sha256"], initial)

            matrix_a = np.eye(32, dtype=np.float64)
            ticket = store.begin(owner="owner-a2", address="A")
            checkpoint_a = store.commit(ticket, matrix_a)
            self.assertNotEqual(checkpoint_a, initial)

            matrix_b = np.full((32, 32), 0.25, dtype=np.float64)
            ticket = store.begin(owner="owner-b", address="B")
            store.commit(ticket, matrix_b)
            restarted = transaction.CheckpointStore(root, experiment_id="test", lineage_id="lineage")
            matrices = restarted.association_matrices()
            self.assertTrue(np.array_equal(matrices["A"], matrix_a))
            self.assertTrue(np.array_equal(matrices["B"], matrix_b))
            before = restarted.durable_fingerprint()
            _ = restarted.association_matrices()
            self.assertEqual(restarted.durable_fingerprint(), before)

    def test_stale_ticket_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "store"
            store = transaction.CheckpointStore(root, experiment_id="test", lineage_id="lineage")
            store.initialize()
            ticket = store.begin(owner="owner", address="A")
            store.abort(ticket, reason="cancel")
            with self.assertRaises(transaction.TransactionError):
                store.commit(ticket, np.zeros((32, 32)))


if __name__ == "__main__":
    unittest.main()

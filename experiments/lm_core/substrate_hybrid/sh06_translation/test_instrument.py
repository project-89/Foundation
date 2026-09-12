"""Unexecuted instrument tests; not a translation result or task experiment."""
from copy import deepcopy
import unittest

from experiments.lm_core.substrate_hybrid.sh06_translation import compare as C


class ComparatorTests(unittest.TestCase):
    def setUp(self):
        self.rows = [{"id": "first", "kind": "query", "output": False,
                      "state": {"memory": [0, 19], "pending": [0, False],
                                "control": {**C.DEFAULTS, "decoded": None, "prediction": None,
                                            "observed": None, "permitted": False,
                                            "remaining": 0, "saturation": False}}},
                     {"id": "second", "kind": "cutoff", "output": 32768}]

    def test_identical_rows_pass(self):
        C.compare(self.rows, deepcopy(self.rows))

    def test_all_sixteen_control_fields_are_compared(self):
        self.assertEqual(len(self.rows[0]["state"]["control"]), 16)
        for field, value in self.rows[0]["state"]["control"].items():
            with self.subTest(field=field):
                changed = deepcopy(self.rows)
                changed[0]["state"]["control"][field] = (
                    not value if type(value) is bool else value + 1 if type(value) is int else 0)
                with self.assertRaises(ValueError):
                    C.compare(self.rows, changed)

    def test_intermediate_coordinates_pending_and_output(self):
        for field in ("memory", "pending"):
            for index in range(2):
                changed = deepcopy(self.rows)
                changed[0]["state"][field][index] = 1
                with self.assertRaises(ValueError):
                    C.compare(self.rows, changed)
        changed = deepcopy(self.rows)
        changed[0]["output"] = True
        with self.assertRaises(ValueError):
            C.compare(self.rows, changed)

    def test_false_and_zero_differ(self):
        changed = deepcopy(self.rows)
        changed[0]["output"] = 0
        with self.assertRaises(ValueError):
            C.compare(self.rows, changed)

    def test_partial_extra_reordered_and_renamed_rows(self):
        renamed = deepcopy(self.rows)
        renamed[0]["id"] = "wrong-id"
        for changed in (self.rows[:-1], self.rows + [self.rows[0]], list(reversed(self.rows)), renamed):
            with self.assertRaises(ValueError):
                C.compare(self.rows, changed)

    def test_duplicate_expected_identity_is_not_a_certificate(self):
        with self.assertRaises(ValueError):
            C.compare([self.rows[0]] * 2, [self.rows[0]] * 2)

    def test_empty_agreement_is_not_a_certificate(self):
        with self.assertRaises(ValueError):
            C.compare([], [])

    def test_decode_duplicates_nonfinite_truncation_and_excess(self):
        for raw in (b'{"id":1,"id":2}\n', b'{"x":NaN}\n', b'{}',
                    b'x' * (4 * 1024**2 + 1)):
            with self.assertRaises(ValueError):
                C.decode_rows(raw)

    def test_decode_complete_records(self):
        self.assertEqual(C.decode_rows(b'{}\n{}\n'), [{}, {}])

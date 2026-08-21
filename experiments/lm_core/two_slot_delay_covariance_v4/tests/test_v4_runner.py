from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path


HERE = Path(__file__).resolve().parents[1]
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import common
import model
import runner
import validate_results


class V4RunnerSyntheticTests(unittest.TestCase):
    def test_static_contract_and_all_hostile_mutants(self) -> None:
        receipt = common.validate_static_contract(hostile=True)
        self.assertEqual(receipt["manifest_rows"], 28824)
        self.assertEqual(receipt["hostile_mutants_rejected"], 36)
        self.assertFalse(receipt["scientific_seed_instantiated"])

    def test_pcg64_state_hash_uses_lossless_u128_hex(self) -> None:
        import numpy as np

        state = np.random.Generator(np.random.PCG64(17)).bit_generator.state
        digest = common.pcg64_state_sha256(state)
        self.assertRegex(digest, r"^[0-9a-f]{64}$")
        changed = json.loads(json.dumps(state))
        changed["state"]["state"] += 1
        self.assertNotEqual(digest, common.pcg64_state_sha256(changed))

    def test_slot_permutation_is_exact_involution(self) -> None:
        import numpy as np

        vector = np.arange(32, dtype=np.float64)
        matrix = np.arange(1024, dtype=np.float64).reshape((32, 32))
        self.assertTrue(np.array_equal(model.slot_swap_vector(model.slot_swap_vector(vector)), vector))
        self.assertTrue(np.array_equal(model.slot_swap_matrix(model.slot_swap_matrix(matrix)), matrix))

    def test_reciprocity_sentinel_is_one_ulp_and_fails(self) -> None:
        import numpy as np

        matrix = np.zeros((32, 32), dtype=np.float64)
        self.assertTrue(model.exact_reciprocity(matrix))
        matrix[0, 16] = np.nextafter(matrix[0, 16], np.inf)
        self.assertFalse(model.exact_reciprocity(matrix))

    def test_sign_test_keeps_zero_on_failure_side(self) -> None:
        differences = [1.0] * 13 + [0.0] * 11
        successes, numerator, p_value = validate_results.exact_sign_p(differences)
        self.assertEqual(successes, 13)
        self.assertEqual(numerator, sum(__import__("math").comb(24, k) for k in range(13, 25)))
        self.assertEqual(p_value, numerator / (1 << 24))

    def test_scientific_mode_rejects_before_creating_output_without_authority(self) -> None:
        with tempfile.TemporaryDirectory(prefix="v4-no-authority-") as temporary:
            output = Path(temporary) / "scientific-output"
            exit_code = runner.main(["--scientific", "--out-dir", str(output)])
            self.assertEqual(exit_code, 2)
            self.assertFalse(output.exists())

    def test_scientific_seed_bank_refuses_non_authorization(self) -> None:
        with tempfile.TemporaryDirectory(prefix="v4-fake-seed-bank-") as temporary:
            store = common.AppendOnlyStore(Path(temporary) / "output", 1024 * 1024)
            with self.assertRaises(common.V4Error):
                model.ScientificSeedBank(None, {}, store)  # type: ignore[arg-type]

    def test_synthetic_runs_are_byte_deterministic_and_seed_disjoint(self) -> None:
        with tempfile.TemporaryDirectory(prefix="v4-synthetic-test-") as temporary:
            first = Path(temporary) / "first-synthetic"
            second = Path(temporary) / "second-synthetic"
            result_a = runner.synthetic_self_test(first)
            result_b = runner.synthetic_self_test(second)
            self.assertEqual(result_a, result_b)
            self.assertFalse(result_a["scientific_execution_performed"])
            self.assertFalse(result_a["scientific_seed_instantiated"])
            self.assertEqual(result_a["scientific_unit_ids"], [])

            def inventory(root: Path) -> dict[str, bytes]:
                return {
                    path.relative_to(root).as_posix(): path.read_bytes()
                    for path in root.rglob("*")
                    if path.is_file()
                }

            self.assertEqual(inventory(first), inventory(second))

    def test_array_envelopes_round_trip_and_reject_negative_zero(self) -> None:
        import numpy as np

        value = np.arange(12, dtype=np.float64).reshape((3, 4))
        payload = common.f64le_bytes(value)
        shape, raw = common.parse_f64le(payload)
        self.assertEqual(shape, (3, 4))
        self.assertTrue(np.array_equal(np.frombuffer(raw, dtype="<f8").reshape(shape), value))
        with self.assertRaises(common.V4Error):
            common.f64le_bytes(np.asarray([-0.0], dtype=np.float64))


if __name__ == "__main__":
    unittest.main()

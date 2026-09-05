"""Focused regression for the preserved initial independent FATAL."""

from fractions import Fraction
import json
from pathlib import Path
import subprocess
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from scheduler import ProbeError, canonical, elapsed_pair, replay


def reviewer_tape():
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53,
              59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131]
    denominators = []
    for p in primes:
        d = p
        while (d * p).bit_length() <= 64:
            d *= p
        denominators.append(d)
    return [{"rates": [[str(i), [j + 1 if i == 0 else 1, d]]
                       for i, d in enumerate(denominators)],
             "mark": [0, 1], "hazard": [1, 1]} for j in range(16)]


class LargeCheckpointTests(unittest.TestCase):
    def test_original_counterexample_and_fresh_restart(self):
        tape = reviewer_tape()
        whole = replay(tape)
        expected = sum((1 / sum((Fraction(*rate) for _, rate in row["rates"]), Fraction())
                        for row in tape), Fraction())
        self.assertEqual((expected.numerator.bit_length(), expected.denominator.bit_length()),
                         (30647, 30588))
        self.assertEqual(whole["checkpoint"]["elapsed"], elapsed_pair(expected))
        self.assertEqual(json.loads(canonical(whole)), whole)
        def child(checkpoint, boundary):
            completed = subprocess.run(
                [sys.executable, "-I", "-B", str(Path(__file__).with_name("scheduler.py"))],
                input=canonical({"tape": tape, "checkpoint": checkpoint, "stop_after": boundary}),
                text=True, capture_output=True, timeout=10, check=True)
            return json.loads(completed.stdout)
        prefix = child(None, 8)
        suffix = child(prefix["checkpoint"], 16)
        self.assertEqual(prefix["events"] + suffix["events"], whole["events"])
        self.assertEqual(suffix["checkpoint"], whole["checkpoint"])

    def test_encoding_boundary_without_global_guard_changes(self):
        before = sys.get_int_max_str_digits()
        self.assertIs(type(elapsed_pair(Fraction(2**1023))[0]), int)
        self.assertEqual(elapsed_pair(Fraction(2**1024))[0], "hex:" + format(2**1024, "x"))
        self.assertEqual(sys.get_int_max_str_digits(), before)

    def test_large_encoding_tampering_rejected(self):
        tape = reviewer_tape()
        checkpoint = replay(tape, stop_after=8)["checkpoint"]
        for value in ("hex:0", "HEX:FF", "hex:" + "0" + checkpoint["elapsed"][0][4:], True):
            altered = {**checkpoint, "elapsed": [value, checkpoint["elapsed"][1]]}
            with self.subTest(value=str(value)[:16]), self.assertRaises(ProbeError):
                replay(tape, altered)


if __name__ == "__main__":
    unittest.main(verbosity=2)

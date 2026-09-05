"""Public, seedless developer checks; never a nursery scientific assay."""

import copy
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from scheduler import ProbeError, event, pair, projected_intensity, replay


def row(values=(1, 3), mark=F(1, 4), hazard=F(2)):
    return {"rates": [[str(i), pair(F(q))] for i, q in enumerate(values)],
            "mark": pair(F(mark)), "hazard": pair(F(hazard))}


def reference(values, mark):
    # Independent exact interval partition rather than producer search.
    total = sum(values)
    if total == 0:
        return None
    matches = [str(i) for i, q in enumerate(values)
               if F(sum(values[:i]), total) <= mark < F(sum(values[:i]) + q, total)]
    if len(matches) != 1:
        raise AssertionError("reference partition not unique")
    return matches[0]


class SchedulerTests(unittest.TestCase):
    def test_exact_partition_and_zero_channels(self):
        for rates in ((1, 3), (0, 1, 0, 3), (2, 0, 0), (1, 1, 1), (0, 0)):
            for numerator in range(24):
                with self.subTest(rates=rates, numerator=numerator):
                    actual = event(row(rates, F(numerator, 24)))
                    self.assertEqual(None if actual is None else actual["channel"],
                                     reference(rates, F(numerator, 24)))
        self.assertEqual(event(row(mark=F(1, 4)))["channel"], "1")

    def test_rate_rescaling_changes_time_not_selection(self):
        for k in range(24):
            base = event(row((1, 3), F(k, 24)))
            scaled = event(row((5, 15), F(k, 24)))
            self.assertEqual(base["channel"], scaled["channel"])
            self.assertEqual(F(*base["delay"]), 5 * F(*scaled["delay"]))

    def test_outside_channel_and_counterfeit_unit_clock(self):
        core, outside = F(2), F(6)
        before_probability, after_probability = F(1), core / (core + outside)
        self.assertNotEqual(before_probability, after_probability)
        self.assertEqual(core * before_probability, (core + outside) * after_probability)
        # The deliberately wrong clock loses the raw core intensity.
        self.assertNotEqual(F(1) * after_probability, core)
        self.assertEqual(F(*event(row((2, 6)))["total_rate"]), core + outside)
        self.assertEqual(F(*event(row((2, 6)))["delay"]), F(1, 4))

    def test_projected_channels_sum_without_deduplication(self):
        rates = [["forward", [2, 1]], ["backward", [3, 1]], ["outside", [7, 1]]]
        destinations = {"forward": "core1", "backward": "core1", "outside": "origin"}
        self.assertEqual(projected_intensity(rates, destinations, "core1"), 5)
        with self.assertRaises(ProbeError):
            projected_intensity(rates, {"forward": "core1"}, "core1")

    def test_absorption_consumes_no_time_or_mark(self):
        tape = [row(), row((0, 0)), row((1,))]
        result = replay(tape)
        self.assertTrue(result["absorbed"])
        self.assertEqual(result["checkpoint"]["offset"], 1)
        self.assertEqual(result["checkpoint"]["elapsed"], [1, 2])
        resumed = replay(tape, result["checkpoint"])
        self.assertEqual(resumed["checkpoint"], result["checkpoint"])
        self.assertEqual(resumed["events"], [])

    def test_every_event_boundary_restart(self):
        tape = [row((1, 3), F(0)), row((2, 6), F(3, 4)), row((0, 5), F(1, 2))]
        whole = replay(tape)
        for boundary in range(len(tape) + 1):
            prefix = replay(tape, stop_after=boundary)
            suffix = replay(tape, json.loads(json.dumps(prefix["checkpoint"])))
            self.assertEqual(prefix["events"] + suffix["events"], whole["events"])
            self.assertEqual(suffix["checkpoint"], whole["checkpoint"])

    def test_fresh_interpreter_restart(self):
        tape = [row(), row((3, 2), F(1, 2)), row((1,))]
        def child(checkpoint, stop):
            completed = subprocess.run(
                [sys.executable, "-I", "-B", str(Path(__file__).with_name("scheduler.py"))],
                input=json.dumps({"tape": tape, "checkpoint": checkpoint, "stop_after": stop}),
                text=True, capture_output=True, timeout=10, check=True)
            return json.loads(completed.stdout)
        prefix = child(None, 1)
        suffix = child(prefix["checkpoint"], 3)
        whole = replay(tape)
        self.assertEqual(prefix["events"] + suffix["events"], whole["events"])
        self.assertEqual(suffix["checkpoint"], whole["checkpoint"])

    def test_checkpoint_corruption_and_tape_drift(self):
        tape = [row(), row((2, 3))]
        checkpoint = replay(tape, stop_after=1)["checkpoint"]
        for key, value in (("elapsed", [9, 1]), ("offset", -1), ("offset", True),
                           ("offset", 3), ("schema", True), ("tape_sha256", "wrong")):
            with self.subTest(key=key, value=value), self.assertRaises(ProbeError):
                replay(tape, {**checkpoint, key: value})
        changed = copy.deepcopy(tape)
        changed[1]["rates"][0][1] = [7, 1]
        with self.assertRaises(ProbeError):
            replay(changed, checkpoint)
        stopped = [row((0,)), row()]
        forged = {**replay(stopped)["checkpoint"], "offset": 1}
        with self.assertRaises(ProbeError):
            replay(stopped, forged)

    def test_bad_numeric_inputs_fail_closed(self):
        for field, invalid in (("mark", [1, 1]), ("mark", [-1, 2]),
                               ("mark", [True, 2]), ("mark", [0.5, 1]),
                               ("hazard", [0, 1]), ("hazard", [1, 0]),
                               ("hazard", [2**65, 1])):
            with self.subTest(field=field, invalid=invalid), self.assertRaises(ProbeError):
                event({**row(), field: invalid})
        for invalid in ([], [["x", [-1, 1]]], [["x", [True, 1]]],
                        [["x", [1, 1]], ["x", [2, 1]]], [["x", [1, 1]]] * 33):
            with self.subTest(rates=invalid), self.assertRaises(ProbeError):
                event({**row(), "rates": invalid})

    def test_bounds_and_closed_schema(self):
        for tape in ([], [row()] * 65):
            with self.assertRaises(ProbeError):
                replay(tape)
        for stop in (-1, True, 2):
            with self.assertRaises(ProbeError):
                replay([row()], stop_after=stop)
        with self.assertRaises(ProbeError):
            event({**row(), "future_answer": 7})
        self.assertEqual(len(replay([row()] * 64)["events"]), 64)


if __name__ == "__main__":
    unittest.main(verbosity=2)

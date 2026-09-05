"""Pure fixtures only: no scientific seeds, training, RNG or evolution."""
import copy
import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location("neutral_probe", Path(__file__).with_name("run.py"))
r = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r)


def good():
    return [{
        arm: {"entry": True, "retention": True,
              "accuracy": {"cue": (1.0 if arm in ("learned_correct", "target_specific_oracle") else 0.2),
                           "release": (1.0 if arm in ("learned_correct", "target_specific_oracle") else 0.2)}}
        for arm in r.ARMS
    } for _ in r.PROTOCOL["seed_text"]]


class Contract(unittest.TestCase):
    def test_all_six_terminals(self):
        s = good()
        self.assertEqual(r.classify(s)[0], r.PROTOCOL["terminal_priority"][-1])
        mutations = [
            ("target_specific_oracle", "entry", False),
            ("learned_wrong", "accuracy", {"cue": .5, "release": .5}),
            ("learned_correct", "entry", False),
            ("learned_correct", "retention", False),
            ("learned_no_cue", "accuracy", {"cue": 1., "release": 1.}),
        ]
        for index, (arm, key, value) in enumerate(mutations):
            changed = copy.deepcopy(s)
            changed[0][arm][key] = value
            self.assertEqual(r.classify(changed)[0], r.PROTOCOL["terminal_priority"][index])

    def test_no_pooling_and_both_controls_both_endpoints(self):
        for control in ("learned_no_cue", "untrained_correct"):
            for ep in ("cue", "release"):
                s = good()
                s[3][control]["accuracy"][ep] = .8
                self.assertEqual(r.classify(s)[0], "NO_ACCURACY_ADVANTAGE")

    def test_neutral_pairing_and_no_cue_target_erasure(self):
        bank = r.np.arange(16 * r.m.N, dtype=float).reshape(16, r.m.N) / 100
        association = r.np.ones((7, 7), dtype=complex)
        initial, specs, meta = r.batch_specs(bank, association)
        self.assertEqual(initial.shape, (400, 14))
        for theta, spec, (target, start, arm) in zip(initial, specs, meta, strict=True):
            self.assertTrue(r.np.array_equal(theta, bank[start]))
            self.assertTrue(r.np.array_equal(spec[2][7:], r.np.zeros(7)))
            if arm == "learned_no_cue":
                self.assertTrue(r.np.array_equal(spec[2], r.np.zeros(14)))
                self.assertEqual(spec[3], 0.)
                self.assertTrue(r.np.array_equal(spec[1], association))

    def test_endpoint_binds_persisted_state(self):
        state = r.m.harmonic_state(3)
        row = r.m.endpoint_receipt(state, 5, 3)
        self.assertTrue(row["requested_output_correct"])
        self.assertEqual(row["output_requested_error"], row["output_distance_by_address"][2])
        self.assertEqual(row["state_sha256"], r.m.digest_float64(state))

    def test_neutral_generator_signature(self):
        import ast
        import inspect
        self.assertEqual(list(inspect.signature(r.initial_bank).parameters), ["seed_text"])
        names = {n.id for n in ast.walk(ast.parse(inspect.getsource(r.initial_bank)))
                 if isinstance(n, ast.Name)}
        self.assertTrue(names.isdisjoint({"target", "arm", "requested", "outcome"}))

    def test_exact_accuracy_margin(self):
        s = good()
        for row in s:
            row["learned_correct"]["accuracy"] = {"cue": .75, "release": .75}
            row["learned_no_cue"]["accuracy"] = {"cue": .45, "release": .45}
        self.assertEqual(r.classify(s)[0], r.PROTOCOL["terminal_priority"][-1])


if __name__ == "__main__":
    unittest.main()

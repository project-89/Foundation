"""Planted tapes only: machinery, not stochastic performance or evaluation data."""
from dataclasses import replace
import unittest
from unittest.mock import patch
from pathlib import Path

from . import controller as C
from experiments.lm_core.substrate_hybrid.rr03_language_memory_v1.test_bank import LOW, HIGH, UP

FALSE_READ = LOW * C.M.SAMPLES
TRUE_READ = HIGH * C.M.SAMPLES
ABSTAIN_READ = HIGH * 4096 + LOW * 4096
ENVELOPE = ((UP,),) * 8


class ControllerTests(unittest.TestCase):
    def test_policy_exhaustive_cases(self):
        for known in (False, True):
            for prediction in (None, False, True):
                for observed in (False, True):
                    expected = (("acquire", 2) if not known else
                                ("reacquire", 8) if prediction is None else
                                ("agree", 0) if prediction == observed else ("revise", 8))
                    self.assertEqual(C.policy(known, prediction, observed), expected)

    def test_policy_rejects_boolean_integer_aliases(self):
        for args in ((1, None, True), (False, 0, True), (False, None, 1)):
            with self.assertRaises(ValueError):
                C.policy(*args)

    def test_cue_is_fixed_public_sparse_and_value_independent(self):
        state = C.initial(16, 24, 4)
        altered = replace(state, values=(300,) * 16, seen=b"\xff" * 3)
        for atom in range(24):
            cue = C.cue_for(state, atom)
            self.assertEqual(sum(x != 0 for x in cue), 4)
            self.assertTrue(set(cue) <= {-1, 0, 1})
            self.assertEqual(cue, C.cue_for(altered, atom))

    def test_unseen_is_not_accidental_crosstalk_answer(self):
        state = C.initial(1, 8, 1)
        raw = C.B.read(state.values, C.cue_for(state, 0), TRUE_READ)
        self.assertIs(raw.decision, True)
        self.assertIsNone(C.read(state, 0, TRUE_READ).decision)
        self.assertEqual(C.read(state, 0, TRUE_READ).samples, C.M.SAMPLES)

    def test_acquisition_has_two_rounds_and_charged_knownness(self):
        state = C.initial(1, 8, 1)
        result = C.observe(state, 0, True, TRUE_READ, ENVELOPE)
        self.assertEqual((result.mode, result.rounds, result.proposals), ("acquire", 2, 2))
        self.assertTrue(result.state.known(0))
        self.assertFalse(result.state.known(1))
        self.assertFalse(state.known(0))
        self.assertEqual(result.endpoint_samples, C.M.SAMPLES + 4 * C.R.TRIALS)
        self.assertEqual(result.used_training_bytes, 2 * C.R.TRAIN_BYTES)
        self.assertEqual(result.provided_training_bytes, 8 * C.R.TRAIN_BYTES)
        self.assertEqual(len(C.checkpoint(result.state)), 18 + 3 + 1)

    def test_seen_abstention_reacquires_and_mismatch_revises(self):
        state = replace(C.initial(1, 8, 1), seen=b"\x01")
        for tape, mode in ((ABSTAIN_READ, "reacquire"), (FALSE_READ, "revise")):
            result = C.observe(state, 0, True, tape, ENVELOPE)
            self.assertEqual((result.mode, result.rounds), (mode, 8))
            self.assertEqual(result.proposals, 8)
            self.assertFalse(result.knownness_changed)

    def test_agreement_has_no_training_proposal(self):
        state = replace(C.initial(1, 8, 1), seen=b"\x01")
        with patch.object(C.B, "write") as writer:
            result = C.observe(state, 0, True, TRUE_READ, ENVELOPE)
            writer.assert_not_called()
        self.assertEqual(result.state, state)
        self.assertEqual((result.mode, result.proposals, result.used_training_bytes), ("agree", 0, 0))

    def test_disabled_learning_keeps_both_bank_and_knownness(self):
        state = C.initial(1, 8, 1)
        result = C.observe(state, 0, True, FALSE_READ, ENVELOPE, learning=False)
        self.assertEqual(result.state, state)
        self.assertEqual((result.proposals, result.changed_coordinates), (2, 0))
        self.assertFalse(result.knownness_changed)
        self.assertGreater(result.admitted_proposals, 0)

    def test_controller_composes_exact_primitive_rounds(self):
        state = C.initial(4, 8, 4)
        tapes = ((UP,) * 4,) * 8
        cue = C.cue_for(state, 0)
        expected = C.B.write(state.values, cue, False, tapes[0]).values
        expected = C.B.write(expected, cue, False, tapes[1]).values
        actual = C.observe(state, 0, False, TRUE_READ, tapes)
        self.assertEqual(actual.state.values, expected)
        self.assertEqual(actual.proposals, 8)

    def test_query_does_not_write_or_require_observation(self):
        state = replace(C.initial(1, 8, 1), seen=b"\x01")
        before = C.checkpoint(state)
        self.assertIs(C.read(state, 0, FALSE_READ).decision, False)
        self.assertIs(C.read(state, 0, TRUE_READ).decision, True)
        self.assertEqual(C.checkpoint(state), before)

    def test_malformed_late_tape_prevents_first_read_and_write(self):
        state = C.initial(1, 8, 1)
        bad = ENVELOPE[:-1] + ((b"bad",),)
        with patch.object(C.B, "read") as reader, patch.object(C.B, "write") as writer:
            with self.assertRaises(ValueError):
                C.observe(state, 0, True, TRUE_READ, bad)
            reader.assert_not_called()
            writer.assert_not_called()

    def test_checkpoint_canonical_roundtrip_and_bit_accounting(self):
        for atoms in (1, 8, 9, 256, 65536):
            state = C.initial(4, atoms, 4)
            raw = C.checkpoint(state)
            self.assertEqual(len(raw), 18 + 3 * 4 + (atoms + 7) // 8)
            self.assertEqual(C.restore(raw), state)
            self.assertEqual(C.checkpoint(C.restore(raw)), raw)

    def test_checkpoint_preserves_permission_across_restart(self):
        state = C.observe(C.initial(1, 8, 1), 0, True, TRUE_READ, ENVELOPE).state
        restored = C.restore(C.checkpoint(state))
        self.assertEqual(C.observe(state, 0, False, TRUE_READ, ENVELOPE),
                         C.observe(restored, 0, False, TRUE_READ, ENVELOPE))

    def test_noncanonical_checkpoint_and_domain_rejected(self):
        raw = C.checkpoint(C.initial(1, 1, 1))
        for bad in (b"", raw + b"\0", raw[:-1], bytearray(raw),
                    b"wrong!" + raw[6:], raw[:-1] + b"\x80",
                    raw[:9] + b"\x02" + raw[10:]):
            with self.assertRaises(ValueError):
                C.restore(bad)
        for args in ((0, 8, 1), (1, 0, 1), (4, 8, 2), (1, 8, 4), (True, 8, 1)):
            with self.assertRaises(ValueError):
                C.initial(*args)

    def test_bad_atom_or_flag_rejected_before_sampler(self):
        state = C.initial(1, 1, 1)
        for atom in (-1, 1, True, "0"):
            with self.assertRaises(ValueError):
                C.observe(state, atom, True, TRUE_READ, ENVELOPE)
        with self.assertRaises(ValueError):
            C.observe(state, 0, True, TRUE_READ, ENVELOPE, learning=1)

    def test_formal_source_inventory_only_no_compiler(self):
        from . import formal_check as F
        source = Path(__file__).with_name("BankController.lean").read_text()
        self.assertEqual(F.source_check(source), source.encode())
        for bad in (source.replace("theorem local_initial", "theorem renamed"),
                    source + "\naxiom forged : False\n",
                    source.replace("#print axioms local_initial", "")):
            with self.assertRaises(ValueError):
                F.source_check(bad)

    def test_formal_axiom_parser_planted_allowlist_and_empty(self):
        from . import formal_check as F
        for message in ("does not depend on any axioms", "depends on axioms: [propext, Classical.choice, Quot.sound]"):
            log = "\n".join(f"'{F.NAMESPACE}.{name}' {message}" for name in F.OWNED)
            self.assertEqual(len(F.parse_axioms(log)), 16)

    def test_formal_axiom_parser_rejects_missing_duplicate_and_escape(self):
        from . import formal_check as F
        rows = [f"'{F.NAMESPACE}.{name}' depends on axioms: [propext]" for name in F.OWNED]
        for log in ("\n".join(rows[:-1]), "\n".join(rows + rows[:1]),
                    "\n".join(rows).replace("[propext]", "[sorryAx]", 1)):
            with self.assertRaises(ValueError):
                F.parse_axioms(log)

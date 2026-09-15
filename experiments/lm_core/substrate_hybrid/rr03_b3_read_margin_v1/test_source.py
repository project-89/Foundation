"""Eight source-only tests. All axiom transcripts here are planted strings."""
import hashlib
from pathlib import Path
import unittest

from . import formal_check as F


def transcript():
    names = [F.B1.NAMESPACE + "." + n for n in F.B1.OWNED]
    names += [F.NAMESPACE + "." + n for n in F.OWNED]
    return "\n".join(f"'{n}' depends on axioms: [propext, Classical.choice, Quot.sound]" for n in names)


class SourceChecks(unittest.TestCase):
    def setUp(self):
        self.raw = Path(__file__).with_name("ReadMargin.lean").read_bytes()
        self.source = self.raw.decode()
        self.b1 = Path(F.B1_PATH).read_bytes()

    def test_source_and_assembly(self):
        self.assertEqual(F.source_check(self.source), self.raw)
        audit, names = F.assemble(self.b1, self.raw)
        self.assertEqual(len(F.OWNED), 21)
        self.assertEqual(audit.count(b"RR03_B3_BEGIN "), len(names))
        self.assertIn(self.b1.splitlines()[2], audit)
        self.assertNotIn(F.IMPORT.encode(), audit)
        self.assertEqual(audit.count(b"import Foundation.Rung0_Substrate.ExecutableAssociationKernel"), 1)

    def test_proof_escapes_rejected(self):
        for escape in ("sorry", "admit", "native_decide", "sorryAx", "axiom extra : True",
                       "opaque extra : True", "unsafe def extra := 1", "partial def extra := 1", "#eval 1"):
            with self.subTest(escape=escape), self.assertRaises(ValueError):
                F.source_check(self.source + "\n" + escape + "\n")

    def test_theorem_census(self):
        with self.assertRaises(ValueError):
            F.source_check(self.source.replace("theorem argument_bound", "theorem renamed_bound", 1))
        with self.assertRaises(ValueError):
            F.source_check(self.source + "\ntheorem extra : True := by trivial\n")

    def test_axiom_command_census(self):
        line = "#print axioms argument_bound\n"
        for text in (self.source.replace(line, "", 1), self.source + line):
            with self.assertRaises(ValueError):
                F.source_check(text)

    def test_valid_planted_axiom_transcripts(self):
        self.assertEqual(len(F.parse_axioms(transcript())), 37)
        empty = transcript().replace("depends on axioms: [propext, Classical.choice, Quot.sound]",
                                     "does not depend on any axioms")
        self.assertTrue(all(not value for value in F.parse_axioms(empty).values()))

    def test_missing_and_duplicate_transcripts(self):
        text = transcript()
        for i in (0, 16, 36):
            lines = text.splitlines()
            for invalid in ("\n".join(lines[:i] + lines[i+1:]), text + "\n" + lines[i]):
                with self.subTest(i=i), self.assertRaises(ValueError):
                    F.parse_axioms(invalid)

    def test_untrusted_axiom_rejected(self):
        for bad in ("sorryAx", "Custom.extra", "Lean.ofReduceBool"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                F.parse_axioms(transcript().replace("propext", bad))

    def test_assembly_drift_rejected(self):
        self.assertEqual(hashlib.sha256(self.b1).hexdigest(), F.B1_SHA)
        with self.assertRaises(ValueError):
            F.assemble(self.b1 + b"\n", self.raw)
        with self.assertRaises(ValueError):
            F.assemble(self.b1, self.raw.replace(F.IMPORT.encode(), b"import Mathlib\n", 1))
        with self.assertRaises(ValueError):
            F.assemble(self.b1, self.raw + b"\nimport Mathlib\n")

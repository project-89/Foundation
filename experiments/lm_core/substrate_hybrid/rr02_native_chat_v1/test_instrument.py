"""Deterministic planted/negative fixtures only; never load a model."""
import ast
import itertools
from pathlib import Path
import unittest

from . import evaluator as E, protocol as P


def planted(mode="correct"):
    rows = []
    for q in E.queries():
        known = q["amber"] is not None and q["violet"] is not None
        action = E.truth(q) if known else False
        if mode == "opposite":
            action = not action
        rows.append({"query": q, "prompt": P.prompt(q), "prompt_ids": [1, 2],
                     "suffix_ids": [[3], [4]], "scores": [-2.0, -1.0] if action else [-1.0, -2.0],
                     "action": action})
    return rows


class InstrumentTests(unittest.TestCase):
    def test_exact_census(self):
        qs = E.queries()
        self.assertEqual(len(qs), 72)
        self.assertEqual(len({E.identity(q) for q in qs}), 72)
        self.assertEqual(len(E.complete()), 32)
        self.assertEqual(sum(q["amber"] is None and q["violet"] is None for q in qs), 8)

    def test_truth_table_independent_literal(self):
        expected = {"both": (False, False, False, True),
                    "either": (False, True, True, True),
                    "not_both": (True, True, True, False),
                    "neither": (True, False, False, False)}
        worlds = list(itertools.product((False, True), repeat=2))
        for op, values in expected.items():
            for (a, b), value in zip(worlds, values, strict=True):
                self.assertIs(E.truth(dict(amber=a, violet=b, operation=op, order=0)), value)

    def test_exact_prompt(self):
        q = dict(amber=False, violet=None, operation="not_both", order=1)
        self.assertEqual(P.prompt(q), "<|im_start|>system\n"
                         "You are a helpful AI assistant named SmolLM, trained by Hugging Face<|im_end|>\n"
                         "<|im_start|>user\nUse the two facts below to answer the question. Answer TRUE or FALSE.\n"
                         "Violet: UNKNOWN\nAmber: FALSE\n"
                         "Is it NOT the case that both Amber and Violet are TRUE?\nAnswer:<|im_end|>\n"
                         "<|im_start|>assistant\n")
        self.assertEqual(P.SUFFIXES, (" FALSE", " TRUE"))

    def test_query_type_and_truth_denials(self):
        q = E.queries()[0]
        for change in ({"amber": 0}, {"violet": "TRUE"}, {"order": True},
                       {"order": 2}, {"operation": []}, {"operation": "xor"}, {"truth": False}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                P.validate(dict(q, **change))
        with self.assertRaises(ValueError):
            E.truth(dict(q, amber=None))

    def test_positive_and_null_rulers(self):
        self.assertEqual(E.rulers()["correct"]["exact_boolean_executor"], 32)
        self.assertEqual(E.rulers()["correct"]["instruction_only_prior"], 24)
        self.assertEqual(E.metric([None] * 32), 0)
        with self.assertRaises(ValueError):
            E.metric([0] * 32)

        # For each masked query, the best single action is evaluated against
        # every compatible world. This is an information ceiling, not fitting.
        partial_ceiling = both_ceiling = 0
        for q in E.queries():
            unknown = [name for name in ("amber", "violet") if q[name] is None]
            if not unknown:
                continue
            labels = [E.truth(dict(q, **dict(zip(unknown, bits, strict=True))))
                      for bits in itertools.product((False, True), repeat=len(unknown))]
            ceiling = max(sum(v is False for v in labels), sum(v is True for v in labels))
            if len(unknown) == 1:
                partial_ceiling += ceiling
            else:
                both_ceiling += ceiling
        self.assertEqual((partial_ceiling, both_ceiling), (48, 24))

    def test_full_positive_summary(self):
        result = E.summarize(planted())
        self.assertEqual(result["status"], "instrument_ready")
        self.assertEqual(result["complete"]["correct"], 32)
        self.assertEqual(result["complement_pairs"]["correct"], 16)
        self.assertEqual(result["order_pairs"]["consistent"], 16)
        self.assertEqual(result["both_unknown"]["correct"], 16)
        self.assertEqual(len(result["partial_rows"]), 64)
        self.assertTrue(all(s["correct"] == 4 for s in result["complete"]["strata"]))

    def test_opposite_and_single_error_fail(self):
        self.assertEqual(E.summarize(planted("opposite"))["complete"]["correct"], 0)
        rows = planted()
        rows[0]["scores"].reverse()
        rows[0]["action"] = not rows[0]["action"]
        result = E.summarize(rows)
        self.assertEqual(result["status"], "vehicle_infeasible")
        self.assertEqual(result["complete"]["correct"], 31)

    def test_copy_is_only_weak_control(self):
        rows = planted()
        for row in rows:
            action = row["query"]["amber"] is True
            row.update(action=action, scores=[-2.0, -1.0] if action else [-1.0, -2.0])
        result = E.summarize(rows)
        self.assertEqual(result["complete"]["correct"], 16)
        self.assertEqual(result["complement_pairs"]["correct"], 0)
        self.assertEqual(result["strong_symbolic_bypass"]["correct"], 32)

    def test_census_corruption_denied(self):
        good = planted()
        for bad in (good[:-1], good + good[:1], [good[0]] + good[:-1], good[::-1]):
            with self.assertRaises(ValueError):
                E.validate_results(bad)

    def test_row_corruption_denied(self):
        mutations = [{"truth": False}, {"prompt": "answer leaked"}, {"action": 0},
                     {"scores": [True, 0]}, {"scores": [float("nan"), 0]},
                     {"scores": [0, float("inf")]}, {"scores": [0]},
                     {"prompt_ids": []}, {"prompt_ids": [True]},
                     {"suffix_ids": [[-1], [2]]}, {"suffix_ids": [[2]]},
                     {"prompt_ids": [1] * 256}]
        for mutation in mutations:
            rows = planted()
            rows[0].update(mutation)
            with self.subTest(mutation=mutation), self.assertRaises(ValueError):
                E.validate_results(rows)

    def test_ties_select_false_without_patch(self):
        rows = planted()
        rows[0].update(scores=[-1.0, -1.0], action=False)
        E.validate_results(rows)
        rows[0]["action"] = True
        with self.assertRaises(ValueError):
            E.validate_results(rows)

    def test_masked_diagnostics_do_not_control_readiness(self):
        rows = planted()
        baseline = E.summarize(rows)
        for row in rows:
            if row["query"]["amber"] is None or row["query"]["violet"] is None:
                row.update(action=True, scores=[-2.0, -1.0])
        altered = E.summarize(rows)
        self.assertEqual(baseline["complete"], altered["complete"])
        self.assertEqual(altered["status"], "instrument_ready")

    def test_no_evaluator_import_in_model_boundary(self):
        folder = Path(__file__).parent
        for name in ("worker.py", "model.py", "protocol.py"):
            tree = ast.parse((folder / name).read_text())
            for node in ast.walk(tree):
                if isinstance(node, (ast.Import, ast.ImportFrom)):
                    names = [a.name for a in node.names] + [getattr(node, "module", "") or ""]
                    self.assertFalse(any("evaluator" in value or "test_instrument" in value for value in names))
        # Static import guard is not an OS-level hostile-worker sandbox proof.


    def test_native_renderer_and_token_agreement(self):
        q = E.queries()[0]
        tokenizer = FakeTokenizer(q)
        self.assertEqual(P.prepare(tokenizer, q), (P.prompt(q), [11, 12]))
        self.assertEqual(tokenizer.calls, [(False, True), (True, False)])
        messages = [{"role": "user", "content": P.user_prompt(q)}]
        self.assertEqual(FakeTokenizer(q).apply_chat_template(
            messages, tokenize=True, add_generation_prompt=True), {"input_ids": [11, 12]})
        self.assertEqual(FakeTokenizer(q).apply_chat_template(
            messages, tokenize=True, add_generation_prompt=True, return_dict=False), [11, 12])

    def test_template_drift_denied(self):
        q = E.queries()[0]
        tokenizer = FakeTokenizer(q)
        tokenizer.chat_template += " "
        with self.assertRaises(ValueError):
            P.prepare(tokenizer, q)
        self.assertEqual(tokenizer.calls, [])

    def test_native_render_and_tokens_denied(self):
        q = E.queries()[0]
        for rendered, ids in ((P.user_prompt(q), [11, 12]),
                              (P.prompt(q).rstrip(), [11, 12]),
                              (P.prompt(q), [12, 11]),
                              (P.prompt(q), [True, 12]),
                              (P.prompt(q), []),
                              (P.prompt(q), [11] * 256)):
            tokenizer = FakeTokenizer(q)
            tokenizer.rendered, tokenizer.native_ids = rendered, ids
            with self.subTest(rendered=rendered, ids=ids), self.assertRaises(ValueError):
                P.prepare(tokenizer, q)

    def test_normalization_preserves_native_and_old_validator(self):
        import copy
        from experiments.lm_core.substrate_hybrid.rr02_composition_v1 import evaluator as old
        rows = planted()
        before = copy.deepcopy(rows)
        old_prompt = old.prompt
        E.summarize(rows)
        self.assertEqual(rows, before)
        self.assertIs(old.prompt, old_prompt)
        with self.assertRaises(ValueError):
            old.validate_results(rows)
        with self.assertRaises(ValueError):
            E.validate_results(E.semantic_rows(rows))


class FakeTokenizer:
    """Structure-only fixture; actual template/tokenizer checks run in worker."""
    chat_template = P.CHAT_TEMPLATE

    def __init__(self, query):
        self.query = query
        self.rendered = P.prompt(query)
        self.native_ids = [11, 12]
        self.calls = []

    def encode(self, text, *, add_special_tokens):
        assert text == self.rendered and add_special_tokens is False
        return [11, 12]

    def apply_chat_template(self, messages, *, tokenize, add_generation_prompt, return_dict=True):
        assert messages == [{"role": "user", "content": P.user_prompt(self.query)}]
        assert add_generation_prompt is True
        self.calls.append((tokenize, return_dict))
        if not tokenize:
            return self.rendered
        return {"input_ids": self.native_ids} if return_dict else self.native_ids


if __name__ == "__main__":
    unittest.main()

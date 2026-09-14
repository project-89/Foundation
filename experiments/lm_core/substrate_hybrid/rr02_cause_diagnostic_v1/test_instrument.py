"""Twenty fixed non-model fixtures; no runtime/model execution or imports."""
import ast
import copy
import itertools
from pathlib import Path
import unittest

from experiments.lm_core.substrate_hybrid.rr02_composition_v1 import evaluator as old
from . import evaluator as E, protocol as P

EOS = 2


def recalculate(record):
    for suffix in record["suffixes"]:
        suffix["total"] = sum(suffix["full_logps"])
        suffix["mean"] = suffix["total"] / len(suffix["ids"])
    for agg in ("total", "mean"):
        record["margin_" + agg] = record["suffixes"][1][agg] - record["suffixes"][0][agg]
        record["action_" + agg] = record["margin_" + agg] > 0


def planted(mode="truth"):
    rows = []
    for ctx in P.contexts():
        value = (ctx["value"] if ctx["kind"] == "copy" else
                 False if ctx["query"]["amber"] is None else E.truth(ctx["query"]))
        if mode == "opposite":
            value = not value
        elif mode == "constant":
            value = False
        scores = []
        for name, texts in P.ENCODINGS.items():
            suffixes = []
            for label, text, ids in zip((False, True), texts, P.SUFFIX_IDS[name], strict=True):
                logps = [-1.0 if value is label else -10.0] * len(ids)
                suffixes.append(dict(text=text, ids=list(ids), joint_ids=[11, 12] + ids,
                                     full_logps=logps, reference_logps=list(logps)))
            record = dict(encoding=name, suffixes=suffixes)
            recalculate(record)
            scores.append(record)
        generation = dict(ids=[2787 if value else 4245, EOS], text=("True" if value else "False") + "<|im_end|>",
                          action=value, stop="eos",
                          first_top5=[dict(id=100+i, logp=-1.0-i, text=str(i)) for i in range(5)])
        rows.append(dict(context=copy.deepcopy(ctx), prompt=P.prompt(ctx), prompt_ids=[11, 12], scores=scores,
                         generation=generation, forward_counts=dict(full=6, reference=9, greedy=2)))
    return rows


class FakeTokenizer:
    chat_template = P.CHAT_TEMPLATE

    def encode(self, text, add_special_tokens=False):
        if add_special_tokens:
            raise AssertionError("special tokens added")
        return [11, 12]

    def apply_chat_template(self, messages, *, tokenize=True, add_generation_prompt=False, return_dict=True):
        if not add_generation_prompt or len(messages) != 1 or messages[0]["role"] != "user":
            raise AssertionError("native call drift")
        if not tokenize:
            return P.native_text(messages[0]["content"])
        return {"input_ids": [11, 12]} if return_dict else [11, 12]


class Fixtures(unittest.TestCase):
    def reject(self, mutate):
        rows = planted()
        mutate(rows)
        with self.assertRaises((ValueError, TypeError, KeyError)):
            E.validate_results(rows, EOS)

    def test_01_census(self):
        contexts = P.contexts()
        self.assertEqual(len(contexts), 164)
        self.assertEqual(len({E.key(c) for c in contexts}), 164)
        self.assertEqual(sum(c["kind"] == "composition" for c in contexts), 160)
        self.assertEqual(sum(c["kind"] == "composition" and c["query"]["amber"] is not None for c in contexts), 128)
        self.assertEqual(contexts[-4:], [dict(kind="copy", format=f, value=v) for f, v in itertools.product(P.FORMATS, (False, True))])

    def test_02_literal_truth(self):
        table = {"both": [False, False, False, True], "either": [False, True, True, True],
                 "not_both": [True, True, True, False], "neither": [True, False, False, False]}
        for op, expected in table.items():
            for order in (0, 1):
                self.assertEqual([E.truth(dict(amber=a, violet=b, operation=op, order=order))
                                  for a, b in itertools.product((False, True), repeat=2)], expected)

    def test_03_exact_prompts(self):
        ctx = P.contexts()[0]
        self.assertEqual(P.prompt(ctx), P.original_prompt(ctx["query"]))
        rules = dict(ctx, wording="explicit_rules")
        self.assertEqual(P.prompt(rules), P.RULES + P.original_prompt(ctx["query"]))
        self.assertEqual(P.prompt(dict(rules, format="native")), P.native_text(P.prompt(rules)))
        self.assertEqual(P.user_text(P.contexts()[-4]), "Repeat exactly this word: FALSE\nAnswer:")
        self.assertEqual(P.user_text(P.contexts()[-1]), "Repeat exactly this word: TRUE\nAnswer:")

    def test_04_public_context_denials(self):
        ctx = P.contexts()[0]
        for bad in (dict(ctx, gold=True), dict(ctx, format=1), dict(ctx, wording="tuned"),
                    dict(ctx, query=dict(ctx["query"], amber=None)),
                    dict(ctx, query=dict(ctx["query"], amber=0)), dict(kind="copy", format="plain", value=1)):
            with self.assertRaises(ValueError):
                P.validate(bad)

    def test_05_rulers(self):
        self.assertEqual(E.rulers(), {"denominator": 32, "correct": {"exact_boolean_executor": 32,
            "opposite": 0, "abstain": 0, "copy_amber": 16, "copy_violet": 16,
            "constant_false": 16, "constant_true": 16, "instruction_only_prior": 24}})

    def test_06_planted_full_summary(self):
        summary = E.summarize(planted(), EOS)
        self.assertEqual((len(summary["cells"]), len(summary["greedy"]), len(summary["copies"]), len(summary["contrasts"])), (24, 4, 28, 88))
        for cell in summary["cells"] + summary["greedy"]:
            self.assertEqual((cell["correct"], cell["complement_reversals"], cell["order_consistent"], cell["both_unknown_correct"]), (32, 16, 16, 16))
            self.assertEqual([s["correct"] for s in cell["strata"]], [4] * 8)
        self.assertTrue(all(c["correct"] for c in summary["copies"]))
        self.assertTrue(summary["reference"]["agreement"])
        self.assertEqual(summary["forward_counts"], dict(full=984, reference=1476, greedy=328))
        self.assertFalse(summary["readiness_qualified"])

    def test_07_negative_metrics(self):
        for mode, correct, comp in (("opposite", 0, 16), ("constant", 16, 0)):
            for cell in E.summarize(planted(mode), EOS)["cells"]:
                self.assertEqual((cell["correct"], cell["complement_reversals"]), (correct, comp))

    def test_08_census_corruption(self):
        self.reject(lambda r: r.pop())
        self.reject(lambda r: r.append(copy.deepcopy(r[0])))
        self.reject(lambda r: r.__setitem__(1, copy.deepcopy(r[0])))
        self.reject(lambda r: r.reverse())

    def test_09_schema_corruption(self):
        self.reject(lambda r: r[0].update(gold=True))
        self.reject(lambda r: r[0].update(prompt="wrong"))
        self.reject(lambda r: r[0]["context"].update(gold=True))
        self.reject(lambda r: r[0].update(prompt_ids=[True]))

    def test_10_numeric_corruption(self):
        for bad in (float("nan"), float("inf"), True, "-1"):
            self.reject(lambda r, b=bad: r[0]["scores"][0]["suffixes"][0]["full_logps"].__setitem__(0, b))
        self.reject(lambda r: r[0]["scores"][0]["suffixes"][0].update(ids=[1]))
        self.reject(lambda r: r[0]["scores"][0]["suffixes"][0].update(reference_logps=[]))

    def test_11_aggregation_and_ties(self):
        self.reject(lambda r: r[0]["scores"][0]["suffixes"][0].update(total=99))
        self.reject(lambda r: r[0]["scores"][0].update(action_total=True))
        self.reject(lambda r: r[0]["scores"][0].update(margin_mean=99))
        rows = planted()
        record = rows[0]["scores"][1]
        for s in record["suffixes"]:
            s["full_logps"] = [-1.0]
        recalculate(record)
        E.validate_results(rows, EOS)
        self.assertFalse(record["action_total"])
        self.assertFalse(record["action_mean"])

    def test_12_aggregation_contrast(self):
        rows = planted()
        record = rows[0]["scores"][0]
        record["suffixes"][0]["full_logps"] = [-1.0] * 3
        record["suffixes"][1]["full_logps"] = [-1.4] * 2
        recalculate(record)
        self.assertTrue(record["action_total"])
        self.assertFalse(record["action_mean"])
        item = next(c for c in E.summarize(rows, EOS)["contrasts"] if c["name"] == "aggregation:plain:original:upper_space")
        self.assertEqual(item["different"], 1)

    def test_13_reference_disagreement_is_data(self):
        rows = planted()
        rows[0]["scores"][0]["suffixes"][0]["reference_logps"][0] -= 0.25
        summary = E.summarize(rows, EOS)
        self.assertEqual(summary["status"], "diagnostic_complete")
        self.assertFalse(summary["reference"]["agreement"])
        self.assertEqual(summary["reference"]["max_token_error"], 0.25)

    def test_14_boundary_disagreement_is_data(self):
        rows = planted()
        rows[0]["scores"][0]["suffixes"][0]["joint_ids"] = [99]
        self.assertEqual(E.summarize(rows, EOS)["joint_tokenization_mismatches"], 1)

    def test_15_leading_parser(self):
        for text, value in ((" true\n", True), ("\tFaLsE.", False), ("TRUE<|im_end|>", True),
                            ("Answer: TRUE", None), ('"True"', None), ("yes", None), ("trueish", None),
                            ("False_", None), ("", None)):
            self.assertIs(P.parse_answer(text), value)

    def test_16_unparsed_is_not_success(self):
        rows = planted()
        for r in rows:
            r["generation"].update(text="I think TRUE", action=None)
        for cell in E.summarize(rows, EOS)["greedy"]:
            self.assertEqual((cell["correct"], cell["parsed"], cell["denominator"], cell["complement_reversals"], cell["order_consistent"]), (0, 0, 32, 0, 0))

    def test_17_generation_corruption(self):
        self.reject(lambda r: r[0]["generation"].update(ids=[EOS, 4, EOS]))
        self.reject(lambda r: r[0]["generation"].update(stop="limit"))
        self.reject(lambda r: r[0]["generation"].update(action=0))
        self.reject(lambda r: r[0]["generation"]["first_top5"][1].update(id=100))
        self.reject(lambda r: r[0]["forward_counts"].update(greedy=8))

    def test_18_realistic_api_default_and_guards(self):
        token = FakeTokenizer()
        ctx = dict(P.contexts()[0], format="native")
        self.assertIsInstance(token.apply_chat_template([{"role": "user", "content": "x"}], add_generation_prompt=True), dict)
        self.assertEqual(P.prepare(token, ctx), (P.prompt(ctx), [11, 12]))
        token.chat_template = "wrong"
        with self.assertRaises(ValueError):
            P.prepare(token, ctx)
        token = FakeTokenizer()
        token.encode = lambda *a, **k: [10] * 249
        with self.assertRaises(ValueError):
            P.prepare(token, ctx)

    def test_19_historical_recomputation(self):
        rows = planted()
        selected = {E.key(r["context"]["query"]): r for r in rows if r["context"]["kind"] == "composition" and
                    r["context"]["format"] == "plain" and r["context"]["wording"] == "original"}
        saved_rows = []
        for q in old.queries():
            record = selected.get(E.key(q), rows[0])["scores"][0]
            saved_rows.append(dict(query=q, scores=[s["total"] for s in record["suffixes"]],
                                   suffix_ids=P.SUFFIX_IDS["upper_space"], action=record["action_total"]))
        history = E.history_comparison(dict(model=dict(rows=saved_rows), summary=dict(complete=dict(correct=32))), "plain", rows)
        self.assertEqual(history["diagnostic_mean_correct"], 32)
        self.assertEqual(history["max_raw_score_difference"], 0)
        self.assertFalse(history["historical_verdict_changed"])

    def test_20_worker_import_boundary(self):
        for name in ("worker.py", "model.py", "protocol.py"):
            tree = ast.parse((Path(__file__).parent / name).read_text())
            for node in ast.walk(tree):
                if isinstance(node, (ast.Import, ast.ImportFrom)):
                    text = ast.unparse(node)
                    self.assertNotIn("evaluator", text)
                    self.assertNotIn("test_instrument", text)
        for bad in ([], [False], [-1], [2**31], [1] * 257):
            with self.assertRaises(ValueError):
                P.token_ids(bad)

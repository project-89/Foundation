"""Sixteen non-model fixtures, run only inside the registered qualification."""
import ast
import copy
import itertools
import json
from pathlib import Path
import unittest
from . import evaluator as E, protocol as P


def planted(mode="truth"):
    rows = []
    for ctx in P.contexts():
        q = ctx.get("query")
        target = ctx["value"] if q is None else False if q["amber"] is None or q["violet"] is None else E.old.truth(q)
        value = not target if mode == "opposite" else False if mode == "constant" else target
        scores = [-5.0, -1.0] if value else [-1.0, -5.0]
        token = P.SUFFIX_IDS[int(value)][0]
        word = P.SUFFIXES[int(value)]
        top = [dict(id=token, logp=-1.0, text=word)] + [dict(id=100+i, logp=-2.0-i, text=str(i)) for i in range(4)]
        generation = dict(ids=[token, P.EOS], text=word + "<|im_end|>", answer_text=word,
                          action=value, stop="eos", first_top5=top)
        rows.append(dict(context=copy.deepcopy(ctx), prompt=P.prompt(ctx), prompt_ids=[11, 12],
            suffix_ids=copy.deepcopy(list(P.SUFFIX_IDS)), joint_ids=[[11, 12] + s for s in P.SUFFIX_IDS],
            scores=scores, reference=list(scores), margin=scores[1] - scores[0], action=value,
            generation=generation, forward_counts=dict(full=2, reference=1, greedy=2)))
    return rows


class FakeTokenizer:
    chat_template = "pinned"
    eos_token_id = P.EOS
    bos_token_id = None

    def encode(self, text, add_special_tokens=False):
        if add_special_tokens:
            raise AssertionError("unexpected special token addition")
        return [11, 12]

    def apply_chat_template(self, messages, *, tokenize=True, add_generation_prompt=False, return_dict=True):
        if not add_generation_prompt or [m["role"] for m in messages] != ["system", "user"]:
            raise AssertionError("native call shape")
        if not tokenize:
            return "".join("<|im_start|>" + m["role"] + "\n" + m["content"] + "<|im_end|>\n" for m in messages) + "<|im_start|>assistant\n"
        return {"input_ids": [11, 12]} if return_dict else [11, 12]


class Fixtures(unittest.TestCase):
    def reject(self, mutate):
        rows = planted()
        mutate(rows)
        with self.assertRaises((ValueError, TypeError, KeyError)):
            E.validate(rows)

    def test_01_literal_truth_and_rulers(self):
        table = {"both": [False, False, False, True], "either": [False, True, True, True],
                 "not_both": [True, True, True, False], "neither": [True, False, False, False]}
        for op, expected in table.items():
            for order in (0, 1):
                self.assertEqual([E.old.truth(dict(amber=a, violet=b, operation=op, order=order))
                                  for a, b in itertools.product((False, True), repeat=2)], expected)
        self.assertEqual(E.old.rulers(), dict(denominator=32, correct=dict(exact_boolean_executor=32,
            opposite=0, abstain=0, copy_amber=16, copy_violet=16, constant_false=16, constant_true=16, instruction_only_prior=24)))

    def test_02_census(self):
        contexts = P.contexts()
        self.assertEqual(len(contexts), 74)
        self.assertEqual([c["query"] for c in contexts[:72]], E.old.queries())
        self.assertEqual(contexts[-2:], [dict(kind="copy", value=v) for v in (False, True)])
        self.assertEqual(len({json.dumps(c, sort_keys=True) for c in contexts}), 74)

    def test_03_planted_complete_gates(self):
        summary = E.summarize(planted())
        self.assertEqual(summary["status"], "instrument_ready")
        for mode in ("forced", "greedy"):
            m = summary[mode]
            self.assertEqual((m["complete"]["correct"], m["complement_pairs"]["correct"], m["order_pairs"]["consistent"]), (32, 16, 16))
            self.assertEqual([s["correct"] for s in m["complete"]["strata"]], [4] * 8)
            self.assertTrue(all(c["correct"] for c in m["copies"]))
        self.assertEqual(summary["forward_counts"], dict(full=148, reference=74, greedy=148))
        self.assertEqual(summary["eos_known_and_copy"], dict(count=34, denominator=34))

    def test_04_opposite_constant_abstain(self):
        for mode, correct in (("opposite", 0), ("constant", 16)):
            summary = E.summarize(planted(mode))
            self.assertEqual(summary["forced"]["complete"]["correct"], correct)
            self.assertFalse(summary["readiness_qualified"])
        rows = planted()
        for r in rows:
            r["generation"].update(answer_text="UNKNOWN", action=None)
        summary = E.summarize(rows)
        self.assertEqual(summary["greedy"]["complete"]["correct"], 0)
        self.assertEqual(summary["greedy"]["complement_pairs"]["correct"], 0)
        self.assertEqual(summary["greedy"]["order_pairs"]["consistent"], 0)
        self.assertFalse(summary["readiness_qualified"])

    def test_05_missing_world_denominators(self):
        for mode in ("forced", "greedy"):
            m = E.summarize(planted())[mode]
            self.assertEqual(m["both_unknown"], dict(correct=16, denominator=32, compatible_world_ceiling=24))
            self.assertEqual(m["partial_unknown"], dict(correct=32, denominator=64, compatible_world_ceiling=48))

    def test_06_public_schema(self):
        ctx = P.contexts()[0]
        for bad in (dict(ctx, target=True), dict(ctx, query=dict(ctx["query"], amber=0)),
                    dict(ctx, query=dict(ctx["query"], order=True)), dict(kind="copy", value=1)):
            with self.assertRaises(ValueError):
                P.validate(bad)
        self.assertEqual(P.messages(ctx)[1]["content"], E.old.prompt(ctx["query"]))
        self.assertEqual(P.messages(P.contexts()[-1])[1]["content"], "Repeat exactly this word: TRUE")

    def test_07_row_census_and_identity(self):
        self.reject(lambda r: r.pop())
        self.reject(lambda r: r.append(copy.deepcopy(r[0])))
        self.reject(lambda r: r.reverse())
        self.reject(lambda r: r.__setitem__(1, copy.deepcopy(r[0])))
        self.reject(lambda r: r[0].update(prompt="wrong"))
        self.reject(lambda r: r[0].update(gold=True))

    def test_08_numeric_actions_and_ties(self):
        for value in (float("nan"), float("inf"), True, "1"):
            self.reject(lambda r, v=value: r[0]["scores"].__setitem__(0, v))
        self.reject(lambda r: r[0].update(action=True))
        self.reject(lambda r: r[0].update(margin=99))
        rows = planted()
        rows[0].update(scores=[-1.0, -1.0], reference=[-1.0, -1.0], margin=0.0, action=False)
        E.validate(rows)
        self.assertFalse(rows[0]["action"])

    def test_09_reference_failure_is_preserved(self):
        rows = planted()
        rows[0]["reference"][0] -= 0.25
        summary = E.summarize(rows)
        self.assertEqual(summary["status"], "vehicle_infeasible")
        self.assertEqual(summary["reference"]["max_error"], 0.25)

    def test_10_token_inventory_and_cap(self):
        self.reject(lambda r: r[0].update(prompt_ids=[True]))
        self.reject(lambda r: r[0].update(prompt_ids=[11] * 249))
        self.reject(lambda r: r[0].update(suffix_ids=[[1], [2]]))
        self.reject(lambda r: r[0].update(joint_ids=[[11], [12]]))
        self.reject(lambda r: r[0]["forward_counts"].update(full=3))

    def test_11_strict_whole_answer(self):
        for text, expected in (("TRUE", True), ("\nFALSE\t", False), ("True", None), ("yes", None),
                               ("TRUE because...", None), ("Answer: TRUE", None), ('"FALSE"', None), ("", None), ("TRUE<|im_end|>", None)):
            self.assertIs(P.parse_answer(text), expected)
        rows = planted()
        rows[0]["generation"].update(answer_text="FALSE because...", action=None)
        self.assertFalse(E.summarize(rows)["readiness_qualified"])

    def test_12_eos_and_top_five(self):
        self.reject(lambda r: r[0]["generation"].update(stop="limit"))
        self.reject(lambda r: r[0]["generation"].update(ids=[P.EOS, 1, P.EOS]))
        self.reject(lambda r: r[0]["generation"]["first_top5"][0].update(id=900))
        self.reject(lambda r: r[0]["generation"].update(action=0))
        rows = planted()
        g = rows[0]["generation"]
        g.update(ids=[g["ids"][0]] + [198] * 7, stop="limit")
        rows[0]["forward_counts"]["greedy"] = 8
        self.assertFalse(E.summarize(rows)["readiness_qualified"])

    def test_13_actual_api_default_shape(self):
        tokenizer, ctx = FakeTokenizer(), P.contexts()[0]
        self.assertIsInstance(tokenizer.apply_chat_template(P.messages(ctx), add_generation_prompt=True), dict)
        self.assertEqual(P.prepare(tokenizer, ctx, "pinned"), (P.prompt(ctx), [11, 12]))
        tokenizer.chat_template = "wrong"
        with self.assertRaises(ValueError):
            P.prepare(tokenizer, ctx, "pinned")
        tokenizer = FakeTokenizer()
        tokenizer.encode = lambda *a, **k: [13]
        with self.assertRaises(ValueError):
            P.prepare(tokenizer, ctx, "pinned")

    def test_14_worker_stream_failure(self):
        from .run import parse_worker
        lock = json.loads(Path(__file__).with_name("model_lock.json").read_text())
        header = dict(parameters_before="a" * 64, model_id=lock["model_id"], revision=lock["revision"])
        final = dict(parameters_after="a" * 64, forward_counts=dict(full=148, reference=74, greedy=148), elapsed_seconds=1.0)
        records = [{"header": header}] + [{"row": r} for r in planted()] + [{"final": final}]
        encode = lambda: "\n".join(json.dumps(r) for r in records)
        self.assertEqual(len(parse_worker(encode())["rows"]), 74)
        final["parameters_after"] = "b" * 64
        with self.assertRaises(ValueError):
            parse_worker(encode())
        records.pop()
        with self.assertRaises(ValueError):
            parse_worker(encode())

    def test_15_model_and_import_boundary(self):
        folder = Path(__file__).parent
        lock = json.loads((folder / "model_lock.json").read_text())
        self.assertEqual(len(lock["files"]), 10)
        self.assertEqual(sum(f["size"] for f in lock["files"].values()), 8060896487)
        self.assertEqual(lock["revision"], "cdbee75f17c01a7cc42f958dc650907174af0554")
        for name in ("model.py", "worker.py", "protocol.py"):
            for node in ast.walk(ast.parse((folder / name).read_text())):
                if isinstance(node, (ast.Import, ast.ImportFrom)):
                    self.assertNotIn("evaluator", ast.unparse(node))
                    self.assertNotIn("test_instrument", ast.unparse(node))
        self.assertIn('memoryview(value.detach().numpy()).cast("B")', (folder / "model.py").read_text())

    def test_16_exact_supervision_delta(self):
        folder = Path(__file__).parent
        old = (folder.parent / "rr01_runtime_repair_v1/process_control.py").read_text()
        new = (folder / "process_control.py").read_text()
        self.assertEqual(new, old.replace("RSS_BYTES = 6 * 1024**3", "RSS_BYTES = 32 * 1024**3"))

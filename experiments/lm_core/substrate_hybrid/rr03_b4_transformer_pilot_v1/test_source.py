"""Source-only tests: planted inputs/fakes, never model load or sampled learner."""
import ast
from contextlib import contextmanager
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import tempfile
import time
import unittest
from unittest.mock import patch

from experiments.lm_core.substrate_hybrid.rr03_b2_semantic_memory_v1 import schema as S
from experiments.lm_core.substrate_hybrid.rr03_language_memory_v1 import world as W
from experiments.lm_core.substrate_hybrid.rr03_b1_controller_world_v1.missions import Engine, Mission
from . import protocol as P, corpus as C, grammar as G, backend as B, experiment as E
from .artifacts import Store
from .results import summarize


class Tokenizer:
    chat_template = "qualified-template"
    eos_token_id = P.EOS
    bos_token_id = None

    def encode(self, text, add_special_tokens=False):
        return [sum(text[i:i+4].encode()) for i in range(0, len(text), 4)]

    def apply_chat_template(self, messages, tokenize, add_generation_prompt, **_):
        text = "".join("<|im_start|>" + m["role"] + "\n" + m["content"] + "<|im_end|>\n"
                       for m in messages) + "<|im_start|>assistant\n"
        return self.encode(text) if tokenize else text


class ProtocolTests(unittest.TestCase):
    def setUp(self):
        self.schema = C.schema_for("dev_a0")

    def test_public_input_only(self):
        raw = P.context("Where is mira?", 16, self.schema.wire())
        self.assertEqual(set(raw), {"text", "now", "schema"})
        with self.assertRaises(ValueError):
            P.messages({**raw, "gold": "bay"})

    def test_current_and_historical_reference(self):
        for selector, expected in ((None, None), (16, 16), ({"ago": 2}, 16)):
            self.assertEqual(P.compile_value(["get", ["ref", "mira", selector]], 18, self.schema),
                             {"op": "query", "time": 18, "value": C.reference("mira", expected)})

    def test_own_reference_observation(self):
        command = P.compile_value(["put", "kit", "at", "", ["ref", "ivo", {"ago": 2}]],
                                  18, self.schema)
        self.assertEqual(command["value"], C.reference("ivo", 16))
        self.assertNotIn("bay", S.canonical(command).decode())

    def test_unknown_and_negation(self):
        self.assertIsNone(P.parse_answer("null", 1, self.schema))
        for value, expected in ((True, False), (False, True), (None, None)):
            command = P.compile_value(["put", "court", "restricted", "", ["not", value]], 22, self.schema)
            self.assertEqual(command["value"], {"lit": expected})

    def test_bad_json_is_not_repaired(self):
        for text in ('```json\nnull\n```', 'null trailing', '{"x":1,"x":2}', 'NaN', '∞'):
            with self.subTest(text=text), self.assertRaises(ValueError):
                P.parse_answer(text, 1, self.schema)

    def test_type_and_time_rejections(self):
        cases = (["get", ["ref", "mira", 23]], ["get", ["ref", "mira", {"ago": 23}]],
                 ["get", ["ref", "mira", True]], ["get", ["ref", "missing", None]],
                 ["get", ["not", ["ref", "mira", None]]],
                 ["put", "court", "restricted", "", ["ref", "mira", None]],
                 ["put", "kit", "at", "", True], ["put", "court", "restricted", "", "bay"],
                 ["deliver", "mira", "kit"], ["get", "missing"])
        for value in cases:
            with self.subTest(value=value), self.assertRaises((ValueError, TypeError)):
                P.compile_value(value, 22, self.schema)

    def test_prompt_native_render_and_limit(self):
        raw = P.context("Where is mira?", 16, self.schema.wire())
        text, ids = P.prepare(Tokenizer(), raw, "qualified-template")
        self.assertEqual(ids, Tokenizer().encode(text))
        self.assertLessEqual(len(ids) + 96, 2048)
        with self.assertRaises(ValueError):
            P.prepare(Tokenizer(), raw, "wrong")
        with self.assertRaises(ValueError):
            P.context("x" * 4097, 1, self.schema.wire())

    def test_model_row_custody(self):
        raw = P.context("Where is mira?", 16, self.schema.wire())
        prompt, ids = P.prepare(Tokenizer(), raw, "qualified-template")
        answer = '["get",["ref","mira",null]]'
        row = dict(context=raw, prompt=prompt, prompt_ids=ids, generated_ids=[5, P.EOS],
                   text=answer + "<|im_end|>", answer_text=answer,
                   parsed=P.parse_answer(answer, 16, self.schema), rejection=None, stop="eos", forwards=2)
        B.validate_row(row, raw)
        for key, value in (("forwards", 3), ("context", {**raw, "now": 17}),
                           ("generated_ids", [P.EOS, 5]), ("parsed", None), ("stop", "limit")):
            with self.subTest(key=key), self.assertRaises(ValueError):
                B.validate_row({**row, key: value}, raw)


class CorpusTests(unittest.TestCase):
    def test_exact_frozen_census(self):
        rows = C.census()
        self.assertEqual(len(rows), 124)
        self.assertEqual(len(set(r.identity for r in rows)), 124)
        self.assertEqual(sum(r.kind == "observe" for r in rows), 88)
        self.assertEqual(sum(r.kind == "query" for r in rows), 32)
        self.assertEqual(sum(r.kind == "mission" for r in rows), 4)
        self.assertEqual(len(E.expected_census()), 1364)
        self.assertEqual(len(set(E.expected_census())), 1364)

    def test_assignment_twins_require_different_memories(self):
        for pair in "ab":
            left, right = C.lineage_rows(f"dev_{pair}0"), C.lineage_rows(f"dev_{pair}1")
            for a, b in zip(left, right, strict=True):
                if a.kind == "query":
                    self.assertEqual(a.language_input(C.schema_for(a.lineage)),
                                     b.language_input(C.schema_for(b.lineage)))
            historical = [(a, b) for a, b in zip(left, right) if a.cohort == "historical_person"]
            self.assertNotEqual(historical[0][0].answer, historical[0][1].answer)

    def test_gold_copy_is_frozen_at_observation(self):
        for lineage in C.LINEAGES:
            rows = C.lineage_rows(lineage)
            copied = next(r for r in rows if r.cohort == "copy_reference")
            later = next(r for r in rows if r.cohort == "copy_after_referent_moves")
            self.assertEqual(copied.answer, later.answer)
            self.assertNotEqual(later.answer, "court")
            event = next(r for r in rows if r.kind == "observe" and r.now == 18)
            self.assertIn("ref", event.expected["value"])
            self.assertEqual(event.expected["value"]["ref"]["at"], 16)

    def test_all_gold_missions_are_feasible_without_a_learner(self):
        # Deterministic evaluator fixture, not a model/sampler/pilot execution.
        for lineage in C.LINEAGES:
            schema = C.schema_for(lineage)
            world = W.World(schema.rooms, schema.edges)
            rows = C.lineage_rows(lineage)
            for row in rows:
                if row.event:
                    world.append(row.event)
            goal = rows[-1].expected
            item, recipient = goal["item"]["lit"], goal["recipient"]["lit"]
            actions = [W.Action("move", "bay")]
            if lineage.endswith("1"):
                actions.append(W.Action("move", "dock"))
            actions.extend((W.Action("pick"), W.Action("move", "dock" if lineage.endswith("0") else "bay"),
                            W.Action("deliver")))
            padded = tuple(actions) + (None,) * (12 - len(actions))
            result = Engine(world, "atrium").run(Mission("planted", item, recipient, 12, padded))
            self.assertTrue(result.complete)
            self.assertEqual(len(result.records), 12)

    def test_grammar_has_no_planted_strawman(self):
        for row in C.census():
            self.assertEqual(G.translate(row.language_input(C.schema_for(row.lineage))), row.expected)
        raw = P.context("Actually, MIRA has moved into dock!", 17, C.schema_for("dev_a0").wire())
        self.assertEqual(G.translate(raw)["value"], {"lit": "dock"})

    def test_fixed_configuration_symmetry(self):
        for arm in E.ARMS:
            config = E.configuration(arm, C.schema_for("dev_a0"))
            self.assertEqual(config["byte_budget"], 16384)
            if config["kind"] in ("bank", "recurrent"):
                self.assertEqual((config["dimension"], config["history_slots"]), (128, 8))


class AccountingTests(unittest.TestCase):
    def test_mismatch_uses_twin_observations_but_target_questions(self):
        experiment = E.Experiment.__new__(E.Experiment)
        experiment.parsed = {r.identity: r.expected for r in C.census()}
        rows = C.lineage_rows("dev_a0")
        observation = next(r for r in rows if r.kind == "observe" and r.now == 13)
        command = experiment.command("mismatched_bank", observation, C.schema_for("dev_a0"))
        self.assertEqual(command["value"], {"lit": "dock"})
        query = next(r for r in rows if r.kind == "query")
        self.assertEqual(experiment.command("mismatched_bank", query, C.schema_for("dev_a0")), query.expected)

    def test_reset_wrapper_uses_real_command_path_in_order(self):
        calls, emitted = [], []

        class FakeClient:
            def __init__(self, checkpoint):
                self.checkpoint, self.audits = checkpoint, []

            def call(self, command):
                calls.append(command)
                self.audits.append({"fixture": True})
                self.checkpoint = b"changed_fixture"
                return {"fixture": True}

        class FakeBudget:
            deadline = time.monotonic() + 300

            def check(self):
                pass

        @contextmanager
        def capture():
            yield {"fixture": True}

        with patch.object(E, "Client", FakeClient):
            client = E.TrackedClient(b"fixture", FakeBudget(), lambda n, r: emitted.append((n, r)),
                                     capture, "reset_bank:fixture", reset_goals=True)
            client.call({"op": "goal"})
        self.assertEqual(calls, [{"op": "reset"}, {"op": "goal"}])
        self.assertEqual([r[1]["stage"] for r in emitted], ["started", "complete", "started", "complete"])

    def test_worker_failure_retains_started_and_failed_operation(self):
        emitted = []

        class BrokenClient:
            def __init__(self, checkpoint):
                self.checkpoint = checkpoint

            def call(self, command):
                raise RuntimeError("planted worker failure")

        class FakeBudget:
            deadline = time.monotonic() + 300

            def check(self):
                pass

        @contextmanager
        def capture():
            yield {"stdout_start": 0, "stdout_end": 9}

        with patch.object(E, "Client", BrokenClient):
            client = E.TrackedClient(b"fixture", FakeBudget(), lambda n, r: emitted.append(r),
                                     capture, "bank:fixture")
            with self.assertRaises(RuntimeError):
                client.call({"op": "query"})
        self.assertEqual([r["stage"] for r in emitted], ["started", "failed"])
        self.assertEqual(emitted[-1]["raw_span"]["stdout_end"], 9)

    def test_empty_prefix_retains_all_denominators(self):
        result = summarize([], [])
        self.assertFalse(result["complete_census"])
        self.assertEqual(result["expected_scores"], 1364)
        for row in result["arms"].values():
            self.assertEqual((row["answerable_queries"], row["queries"], row["missions"]), (28, 32, 4))
            self.assertEqual(row["unexecuted_mission_slots"], 48)
            self.assertEqual(row["mission_successes"], 0)

    def test_missing_unknown_is_not_correct_abstention(self):
        self.assertEqual(summarize([], [])["arms"]["bank"]["unknown_abstentions"], 0)

    def test_duplicate_score_is_rejected(self):
        row = C.lineage_rows("dev_a0")[0]
        score = dict(identity="bank:" + row.identity, arm="bank", lineage=row.lineage,
                     kind=row.kind, cohort=row.cohort, status="language_error", correct=False, covered=False)
        with self.assertRaises(ValueError):
            summarize([score, score], [])

    def test_exclusive_store_and_raw_capture(self):
        with tempfile.TemporaryDirectory() as parent:
            target = Path(parent) / "evidence"
            store = Store(target)
            with self.assertRaises(FileExistsError):
                Store(target)
            with store.capture() as span:
                print("planted raw response")
            self.assertGreater(span["stdout_end"], span["stdout_start"])
            store.object("summary.json", {"completed": False}, terminal=True)
            store.seal("failed_prefix_preserved", "planted_source")
            self.assertEqual((target / "memory_stdout.log").read_text(), "planted raw response\n")
            self.assertTrue((target / "manifest.json").is_file())

    def test_model_and_grammar_do_not_import_evaluator(self):
        directory = Path(__file__).parent
        for name in ("model_worker.py", "protocol.py", "grammar.py", "backend.py"):
            tree = ast.parse((directory / name).read_text())
            imports = [node.module or "" for node in ast.walk(tree) if isinstance(node, ast.ImportFrom)]
            self.assertFalse(any(x.split(".")[-1] in ("corpus", "world", "experiment", "results") for x in imports))

    def test_all_owned_python_parses_without_execution(self):
        for path in Path(__file__).parent.glob("*.py"):
            ast.parse(path.read_text(), filename=str(path))


if __name__ == "__main__":
    unittest.main()

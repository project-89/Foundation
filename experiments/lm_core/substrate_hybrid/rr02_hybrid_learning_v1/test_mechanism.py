"""Disjoint fixture tapes and current-memory/process contracts; no real model."""
import datetime as dt
import inspect
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

from experiments.lm_core.substrate_hybrid.reliable_readout_v1 import mechanism as M
from experiments.lm_core.substrate_hybrid.sh06 import wire
from experiments.lm_core.substrate_hybrid.rr02_qwen_qualification_v1 import evaluator as E, protocol as Q
from . import artifacts, backend, execution, experiment, fixture_data as F, protocol as P, replay
from .memory import Memory, Attention


class Mechanism(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.training = [P.tape(0, 0, "training", i, M.R.TRAIN_BYTES, domain=P.FIXTURE_DOMAIN)[0].hex() for i in range(11)]
        cls.reader = P.tape(0, 0, "facts", 0, M.TAPE_BYTES, domain=P.FIXTURE_DOMAIN)[0].hex()

    def test_fixture_tape_address_and_mask(self):
        raw, bound = P.tape(3, 1, "facts", 0, M.TAPE_BYTES, domain=P.FIXTURE_DOMAIN)
        self.assertTrue(bound["address"].startswith(P.FIXTURE_DOMAIN + "|"))
        self.assertEqual(bound["bytes"], M.TAPE_BYTES)
        self.assertTrue(all(b <= 1 for b in raw[::3]))
        with self.assertRaises(ValueError):
            P.tape(0, 0, "facts", 0, 3, domain="unregistered")
        # Never instantiate an evaluation-domain tape here, even for comparison.

    def test_new_read_epochs_and_closed_ports(self):
        memory = Memory("treatment")
        read = lambda: memory.message(dict(kind="read", sample=P.CENTERS[0], words=self.reader))
        before = memory.snapshot()["memory"]
        self.assertEqual(read()["snapshot"]["memory"], before)
        memory.message(dict(kind="acquire", sample=P.CENTERS[0], observed=False, words=self.training[0]))
        with self.assertRaises(ValueError): read()
        memory.message(dict(kind="acquire", sample=P.CENTERS[0], observed=False, words=self.training[1]))
        first = read()["readout"]
        checkpoint = memory.message(dict(kind="checkpoint"))["checkpoint"]
        with self.assertRaises(ValueError): read()
        memory = Memory("treatment", bytes.fromhex(checkpoint))
        self.assertEqual(read()["readout"], first)
        memory.message(dict(kind="acquire", sample=P.CENTERS[1], observed=True, words=self.training[2]))
        self.assertEqual(read()["readout"], first)
        memory.message(dict(kind="query", sample=P.CENTERS[0], words=self.reader))
        with self.assertRaises(ValueError): read()

    def test_attention_is_normalized_addressed_replacement(self):
        attention = Attention()
        attention._baseline_observe(0, True)
        attention._baseline_observe(1, False)
        before = attention._read(P.CENTERS[0], bytes.fromhex(self.reader), gate=False)
        record = attention.last_attention
        self.assertTrue(before.decision)
        self.assertEqual(record["logits"], [4., 0.])
        self.assertAlmostEqual(sum(record["weights"]), 1.)
        self.assertGreater(record["weighted_value"], 0)
        attention._baseline_observe(0, False)
        self.assertFalse(attention._read(P.CENTERS[0], bytes.fromhex(self.reader), gate=False).decision)
        self.assertEqual(attention.state.memory, (-1, -1))
        self.assertEqual(attention.dot_products, 4)
        self.assertEqual(attention.endpoint_samples, 0)
        for bad in (b"", b"\x03", b"\x0c", b"\x10", b"00"):
            with self.assertRaises(ValueError): Attention(bad)

    def test_every_memory_arm_full_clock(self):
        for arm in P.ARMS:
            with self.subTest(arm=arm):
                memory = Memory(arm)
                for i in (0, 1):
                    memory.message(dict(kind="acquire", sample=P.CENTERS[0], observed=False, words=self.training[i]))
                checkpoint = memory.message(dict(kind="checkpoint"))["checkpoint"]
                original = memory.snapshot()["memory"]
                memory = Memory(arm, bytes.fromhex(checkpoint))
                self.assertEqual(memory.snapshot()["memory"], original)
                memory.message(dict(kind="acquire", sample=P.CENTERS[1], observed=True, words=self.training[2]))
                protected = memory.snapshot()["memory"][1]
                memory.message(dict(kind="query", sample=P.CENTERS[0], words=self.reader))
                memory.message(dict(kind="observe", observed=True))
                for i in range(3, 11):
                    memory.message(dict(kind="advance", words=self.training[i]))
                    self.assertEqual(memory.snapshot()["memory"][1], protected)
                memory.message(dict(kind="read", sample=P.CENTERS[0], words=self.reader))
                memory.message(dict(kind="close"))
                self.assertTrue(memory.terminal)
                if arm in {"no_learning", "context_only", "oracle_facts"}:
                    self.assertEqual(memory.snapshot()["memory"], [0, 0])

    def test_malformed_message_and_observation_guards(self):
        for message in (dict(kind="read", sample=0, words=self.reader, truth=True),
            dict(kind="observe", observed=True), dict(kind="checkpoint"), dict(kind="close"),
            dict(kind="acquire", sample=P.CENTERS[1], observed=True, words=self.training[0]),
            dict(kind="acquire", sample=P.CENTERS[0], observed=1, words=self.training[0]),
            dict(kind="read", sample=True, words=self.reader), dict(kind="read", sample=0, words="00")):
            with self.subTest(kind=message["kind"]), self.assertRaises(ValueError):
                Memory("lookup").message(message)

    def test_real_worker_restart_and_quiescence(self):
        root = Path(__file__).resolve().parents[4]
        with tempfile.TemporaryDirectory(prefix="rr02-process-fixture-") as temporary:
            budget = backend.Budget(root, seconds=120, total_rss=1024**3)
            def worker(restore=None):
                argv = [sys.executable, "-I", "-B", str(root / backend.SOURCE / "memory_worker.py"), "--kind", "lookup"]
                if restore is not None: argv.append("--restore-current")
                return backend.Worker(argv, budget=budget, cwd=root, rss_limit=256 * 1024**2,
                    stderr_path=Path(temporary) / ("restored.stderr" if restore is not None else "initial.stderr"),
                    restore=None if restore is None else dict(kind="restore_current", bytes=restore))
            try:
                first = worker()
                for i in (0, 1):
                    first.exchange(dict(kind="acquire", sample=P.CENTERS[0], observed=True, words=self.training[i]))
                checkpoint = first.exchange(dict(kind="checkpoint"))["checkpoint"]
                with patch("experiments.lm_core.substrate_hybrid.sh06.process_harness.group_present", side_effect=AssertionError("legacy probe invoked")):
                    first.finish()
                second = worker(checkpoint)
                self.assertNotEqual(first.process.pid, second.process.pid)
                self.assertEqual(second.ready["snapshot"]["memory"], [1, 0])
                second.exchange(dict(kind="acquire", sample=P.CENTERS[1], observed=False, words=self.training[2]))
                second.exchange(dict(kind="query", sample=P.CENTERS[0], words=self.reader))
                second.exchange(dict(kind="observe", observed=False))
                for i in range(3, 11): second.exchange(dict(kind="advance", words=self.training[i]))
                second.exchange(dict(kind="close")); second.finish()
                replay.closed_worker(first.accounting(), 256 * 1024**2)
                replay.closed_worker(second.accounting(), 256 * 1024**2)
            finally:
                budget.cleanup()

    def test_producer_refuses_without_claim_or_inference(self):
        state = dict(session_id="fixture", authority_commit="a" * 40, branch="codex/fixture")
        lease = dict(id="fixture", status="active", actor="separate", role="executor", packet="LM-CORE-RIG", mode="write",
            worktree="/fixture", base_commit="a" * 40, branch="codex/fixture", expires_at=(dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=1)).isoformat(),
            write_scope=["output", "claim"])
        execution.check_executor_lease(lease, state, Path("/fixture"), "output", "claim", "separate")
        for field, value in (("role", "producer"), ("actor", "author"), ("write_scope", ["output"]), ("status", "complete")):
            with self.subTest(field=field), self.assertRaises(PermissionError):
                execution.check_executor_lease(dict(lease, **{field: value}), state, Path("/fixture"), "output", "claim", "separate")

    def test_full_disjoint_fixture_and_same_input_replay(self):
        print("SYNTHETIC full census: real in-process memory; fabricated model/process records; no scientific inference", flush=True)
        with tempfile.TemporaryDirectory(prefix="rr02-replay-fixture-") as temporary:
            store = artifacts.Store(Path(temporary) / "corpus")
            engine = F.SyntheticEngine()
            plants = []
            for context in Q.contexts():
                response = engine.model(context)
                store.append("instrument_calls", response)
                plants.append(response["row"])
            store.object("instrument.json", E.summarize(plants))
            experiment.Experiment(engine, store.append, domain=P.FIXTURE_DOMAIN).all_lineages()
            account = engine.close()
            store.finish_streams()
            result = replay.validate(store.directory, account, domain=P.FIXTURE_DOMAIN, check_budget=lambda: None)
            self.assertEqual(result["same_input_replay"]["process_segments"], 160)
            self.assertEqual(result["same_input_replay"]["rows"]["composition"], 1056)
            self.assertEqual(result["same_input_replay"]["rows"]["trajectories"], 704)
            self.assertEqual(result["scientific_lineages_executed"], 8)
            # A planted changed model score must fail without rerunning any tape.
            row = replay.load_lines(store.directory / "models.jsonl")[0]
            row["row"]["margin"] += 1
            from .model_records import validate_row
            with self.assertRaises(ValueError): validate_row(row["row"], row["row"]["context"])

    def test_source_ports_exclude_evaluator_and_inference_from_replay(self):
        root = Path(__file__).parent
        for name in ("memory_worker.py", "model_worker.py"):
            source = (root / name).read_text()
            self.assertNotIn(".experiment", source)
            self.assertNotIn(".protocol as P", source)
            self.assertNotIn(".metrics", source)
            self.assertNotIn(".fixture_data", source)
        self.assertNotIn("super().finish", inspect.getsource(backend.Worker.finish))
        self.assertNotIn("group_present", inspect.getsource(backend.Worker.finish))
        self.assertNotIn("Model(", inspect.getsource(replay))

    def test_failed_plant_seals_vehicle_infeasible_with_no_science(self):
        with tempfile.TemporaryDirectory(prefix="rr02-failed-plant-fixture-") as temporary:
            store = artifacts.Store(Path(temporary) / "corpus")
            engine = F.SyntheticEngine()
            plants = []
            for i, context in enumerate(Q.contexts()):
                response = engine.model(context)
                if i == 0:
                    response["row"] = F.model_row(context, action=True)  # FF/both must be False
                store.append("instrument_calls", response)
                plants.append(response["row"])
            store.object("instrument.json", E.summarize(plants))
            account = engine.close()
            store.finish_streams()
            findings = replay.validate(store.directory, account, domain=P.FIXTURE_DOMAIN, check_budget=lambda: None)
            self.assertEqual(findings["status"], "vehicle_infeasible")
            self.assertEqual(findings["scientific_lineages_executed"], 0)
            store.object("accounting.json", account)
            store.object("findings.json", findings)
            store.seal(dict(fixture=True, credit=False))
            self.assertTrue((store.directory / "COMPLETE.json").is_file())
            self.assertEqual((store.directory / "composition.jsonl").stat().st_size, 0)

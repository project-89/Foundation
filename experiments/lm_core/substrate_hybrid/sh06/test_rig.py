"""Engineering fixtures only. No real model, evaluation namespace or science.

The full-shape fixture uses actual memory primitives and a conspicuous synthetic
relay backend solely to certify the instrument. Production has no such route.
"""
import copy
import datetime as dt
import io
import importlib
from pathlib import Path
import sys
import tempfile
import time
import unittest

from . import (adapter, artifacts, audit_events, experiment, inputs as I,
               instrument, memory_worker, metrics, model_worker, process_harness,
               runtime as R, validate_results, wire)

FIXTURE_DOMAIN = 'SH06_ENGINEERING_V1|test-rig-v1'


class SyntheticRelay:
    def __init__(self):
        self.workers, self.history = {}, []
        self.serial = 0

    def start(self, arm, kind, checkpoint):
        self.serial += 1
        memory = memory_worker.Memory(kind, None if checkpoint is None else bytes.fromhex(checkpoint))
        self.workers[arm] = (memory, self.serial)
        return {'kind': 'ready', 'snapshot': memory.snapshot(), 'pid': self.serial, 'segment': self.serial}

    def memory(self, arm, request):
        return self.workers[arm][0].message(request)

    def finish_memory(self, arm):
        _, serial = self.workers.pop(arm)
        self.history.append({'arm': arm, 'segment': serial, 'pid': serial, 'closed': True, 'exit_code': 0})

    def model(self, queries):
        return [{'action': q['prediction'] is True,
                 'scores': [-1.0, 0.0] if q['prediction'] is True else [0.0, -1.0]} for q in queries]

    def accounting(self):
        return {'memory_segments': self.history, 'model': {'closed': True, 'exit_code': 0},
                'parameters_before_sha256': 'synthetic-not-model', 'parameters_after_sha256': 'synthetic-not-model'}


class WireTests(unittest.TestCase):
    def test_all_candidate_modules_import_without_model_or_launch(self):
        for name in ('backend', 'execution', 'model_runtime', 'provision_model', 'runner'):
            importlib.import_module('experiments.lm_core.substrate_hybrid.sh06.'+name)
        self.assertNotIn('torch', sys.modules)
        self.assertNotIn('transformers', sys.modules)

    def test_canonical_closed_messages(self):
        good = {'kind': 'read', 'sample': 32768, 'words': ('000000'*6)}
        self.assertEqual(wire.decode(wire.stable(good), 500), good)
        for raw in (b'{"x":1,"x":2}\n', b'{"x":NaN}\n', b'{ "x":1}\n', b'{}', b'[]\n'):
            with self.subTest(raw=raw), self.assertRaises((ValueError, UnicodeError)):
                wire.decode(raw, 500)
        with self.assertRaises(ValueError):
            wire.fields({'kind': 'read', 'truth': True}, {'kind'})

    def test_seed_fixture_is_disjoint_and_reproducible(self):
        self.assertNotEqual(FIXTURE_DOMAIN, I.DOMAIN)
        # Never instantiate the scientific domain in qualification.
        raw = I.tape(0, 0, 'heldout', 0, domain=FIXTURE_DOMAIN)
        self.assertEqual(raw, I.tape(0, 0, 'heldout', 0, domain=FIXTURE_DOMAIN))
        self.assertNotEqual(raw, I.tape(0, 0, 'detection', 0, domain=FIXTURE_DOMAIN))
        self.assertEqual(len(raw), 18)
        self.assertTrue(all(raw[i] <= 1 for i in range(0, len(raw), 3)))
        self.assertEqual(I.seed_bytes(1, 2, 'heldout', 3, domain=FIXTURE_DOMAIN),
                         (FIXTURE_DOMAIN+'|1|2|heldout|3').encode())


class MemoryTests(unittest.TestCase):
    def test_epoch_and_wire_rejections(self):
        obj = memory_worker.Memory('substrate')
        for message in ({'kind': 'close'}, {'kind': 'checkpoint'},
                        {'kind': 'observe', 'observed': True},
                        {'kind': 'query', 'sample': 32768, 'words': '000000'*6},
                        {'kind': 'read', 'sample': 32768, 'words': '000000'*6, 'truth': False},
                        {'kind': 'read', 'sample': True, 'words': '000000'*6}):
            with self.subTest(message=message), self.assertRaises(ValueError):
                obj.message(message)

    def test_baseline_immediate_observation_and_checkpoint(self):
        tape = bytes(R.TRAIN_BYTES).hex()
        read = {'kind': 'read', 'sample': 32768, 'words': '000000'*6}
        for kind in ('lookup', 'recurrent', 'context_only'):
            obj = memory_worker.Memory(kind)
            for label in (True, False):
                obj.message({'kind': 'acquire', 'sample': 32768, 'observed': label, 'words': tape})
            current = obj.message({'kind': 'checkpoint'})['bytes']
            after = memory_worker.Memory(kind, bytes.fromhex(current))
            self.assertEqual(obj.state.memory, after.state.memory)
            self.assertFalse(after.state.busy)
            self.assertEqual(obj.message(read)['prediction'], after.message(read)['prediction'])
            self.assertEqual(obj.proposals, 0)
            self.assertEqual(obj.observations, 2)

    def test_acquisition_wrapper_matches_qualified_runtime(self):
        for label in (False, True):
            data = I.tape(int(label), 0, 'training', 0, domain=FIXTURE_DOMAIN)
            expected = R.acquire(R.Runtime(), 32768, label, data)
            obj = memory_worker.Memory('substrate')
            obj.message({'kind': 'acquire', 'sample': 32768, 'observed': label, 'words': data.hex()})
            self.assertEqual(obj.state, expected)
            self.assertEqual(obj.proposals, 1)
            self.assertLessEqual(obj.state_changes, obj.guard_admitted)


class ModelBoundaryTests(unittest.TestCase):
    def test_batch_is_real_sequential_calls_not_cached_scores(self):
        class FakeFrozen(adapter.FrozenTransformer):
            def __init__(self):
                self.calls, self.checks = [], 0
            def assert_frozen(self):
                self.checks += 1
            def _scores(self, cue, prediction):
                self.calls.append((cue, prediction))
                return (0.0, 1.0) if prediction else (1.0, 0.0)
        model = FakeFrozen()
        queries = [{'cue': 'amber', 'prediction': True}]*4
        result = model.decide_batch(queries)
        self.assertEqual(len(model.calls), 4)
        self.assertEqual(model.checks, 2)
        self.assertTrue(all(row['action'] for row in result))
        with self.assertRaises(ValueError):
            model.decide_batch([{'cue': 'amber', 'prediction': True, 'truth': True}])

    def test_model_worker_rejects_private_fields(self):
        class Fake:
            before = '0'*64
        incoming = io.BytesIO(wire.stable({'kind': 'infer', 'queries': [], 'world': [True, False]}))
        with self.assertRaises(ValueError):
            model_worker.serve(Fake(), incoming, io.BytesIO())


class ProcessTests(unittest.TestCase):
    def test_failed_store_flush_cannot_skip_cleanup(self):
        from .runner import cleanup_after_failure
        called = []
        class StoreFailure:
            def close_unsealed(self):
                called.append('store')
                raise OSError('planted disk-full failure')
        class BudgetFailure:
            def cleanup(self):
                called.append('cleanup')
                raise RuntimeError('planted group cleanup failure')
        original = ValueError('planted original failure')
        with self.assertRaises(BaseExceptionGroup) as caught:
            cleanup_after_failure(StoreFailure(), BudgetFailure(), original)
        self.assertEqual(called, ['store', 'cleanup'])
        self.assertIs(caught.exception.exceptions[0], original)
        self.assertEqual(len(caught.exception.exceptions), 3)

    def test_executor_gate_rejects_producer_without_alternate_run_mode(self):
        from .execution import check_executor_lease
        state = {'session_id': 'synthetic-session', 'authority_commit': 'a'*40, 'branch': 'synthetic'}
        lease = {'id': 'synthetic-session', 'status': 'active', 'actor': 'synthetic-executor',
                 'role': 'executor', 'packet': 'LM-CORE-RIG', 'mode': 'write', 'worktree': '/synthetic',
                 'base_commit': 'a'*40, 'branch': 'synthetic', 'write_scope': ['out', 'claim.json'],
                 'expires_at': (dt.datetime.now(dt.timezone.utc)+dt.timedelta(minutes=5)).isoformat()}
        check_executor_lease(lease, state, '/synthetic', 'out', 'claim.json', 'synthetic-executor')
        for field, value in [('actor', 'producer'), ('role', 'builder'), ('status', 'closed'),
                             ('mode', 'read'), ('write_scope', ['out']), ('base_commit', 'b'*40)]:
            with self.subTest(field=field), self.assertRaises(PermissionError):
                check_executor_lease({**lease, field: value}, state, '/synthetic', 'out',
                                     'claim.json', 'synthetic-executor')

    def test_actual_memory_restart_has_new_process_current_payload(self):
        root = Path(__file__).resolve().parents[4]
        with tempfile.TemporaryDirectory(prefix='sh06-engineering-process-') as directory:
            budget = process_harness.Budget(directory, seconds=20, min_free=0)
            argv = [sys.executable, '-I', '-B', str(root/'experiments/lm_core/substrate_hybrid/sh06/memory_worker.py'),
                    '--arm-kind', 'lookup']
            try:
                first = process_harness.Worker(argv, budget=budget, cwd=root, rss_limit=128*1024**2,
                                               stderr_path=Path(directory)/'first.stderr')
                for label in (False, True):
                    first.exchange({'kind': 'acquire', 'sample': 32768, 'observed': label,
                                    'words': bytes(R.TRAIN_BYTES).hex()})
                saved = first.exchange({'kind': 'checkpoint'})
                first.finish()
                second = process_harness.Worker(argv+['--restore-current'], budget=budget, cwd=root,
                    rss_limit=128*1024**2, stderr_path=Path(directory)/'second.stderr',
                    restore={'kind': 'restore_current', 'bytes': saved['bytes']})
                self.assertNotEqual(first.process.pid, second.process.pid)
                self.assertEqual(saved['snapshot']['memory'], second.ready['snapshot']['memory'])
                result = second.exchange({'kind': 'read', 'sample': 32768, 'words': '000000'*6})
                self.assertIs(result['prediction'], True)
                second.abort()
            finally:
                budget.cleanup()

    def test_startup_timeout_cleans_actual_group(self):
        with tempfile.TemporaryDirectory(prefix='sh06-engineering-timeout-') as directory:
            budget = process_harness.Budget(directory, seconds=10, min_free=0)
            try:
                with self.assertRaises(TimeoutError):
                    process_harness.Worker([sys.executable, '-I', '-B', '-c', 'import time;time.sleep(5)'],
                        budget=budget, cwd=directory, rss_limit=128*1024**2,
                        stderr_path=Path(directory)/'timeout.stderr', message_seconds=0.15)
            finally:
                budget.cleanup()
            self.assertTrue(all(worker.closed for worker in budget.workers))

    def test_oversized_unsolicited_response_rejected(self):
        with tempfile.TemporaryDirectory(prefix='sh06-engineering-stream-') as directory:
            budget = process_harness.Budget(directory, seconds=10, min_free=0)
            try:
                with self.assertRaises((ValueError, RuntimeError)):
                    process_harness.Worker([sys.executable, '-I', '-B', '-c',
                        'import sys;sys.stdout.write("x"*70000);sys.stdout.flush()'],
                        budget=budget, cwd=directory, rss_limit=128*1024**2,
                        stderr_path=Path(directory)/'stream.stderr')
            finally:
                budget.cleanup()


class FullShapeFixtureTests(unittest.TestCase):
    def test_complete_disjoint_fixture_and_hostile_raw_mutations(self):
        started = time.monotonic()
        data = {name: [] for name in ('events', 'inputs', 'lineages', 'routing', 'trajectories')}
        relay = SyntheticRelay()
        gates = instrument.run(relay)
        self.assertEqual(gates['status'], 'instrument_pass')
        engine = experiment.Experiment(relay, lambda name, row: data[name].append(row), domain=FIXTURE_DOMAIN)
        # Full verdict scale, actual memory/control rules, disjoint pseudorandom
        # words. No evaluation-domain draw or real transformer is permitted.
        for w in range(4):
            for r in range(8):
                engine.lineage(w, r)
                self.assertLess(time.monotonic()-started, 900, 'engineering fixture budget')
        self.assertEqual(len(data['routing']), 32256)
        self.assertEqual(len(data['trajectories']), 17280)
        def check_budget():
            self.assertLess(time.monotonic()-started, 900, 'full engineering fixture/replay budget')
        totals = audit_events.validate(data['events'], data['routing'], data['trajectories'],
                                      data['inputs'], data['lineages'], relay.accounting(), domain=FIXTURE_DOMAIN,
                                      check_budget=check_budget)
        self.assertEqual(len(totals), 256)
        summary = validate_results.summarize_validated(data['routing'], data['trajectories'], gates,
                                                      domain=FIXTURE_DOMAIN)
        self.assertFalse(summary['credit'])
        self.assertEqual(len(summary['per_lineage']), 32)
        # Each null/control must satisfy its own instrument rules at full scale.
        for row in data['routing']:
            if row['arm'] == 'context_only':
                self.assertIsNone(row['prediction'])
            if row['arm'] == 'lookup' and ((row['cell'] == 0 and row['boundary'] >= 1) or
                                           (row['cell'] == 1 and row['boundary'] >= 4)):
                self.assertIs(row['prediction'], row['truth'])
        for row in totals:
            if row['arm'] == 'no_learning':
                self.assertEqual(row['state_changes'], 0)
        # No metric output is reported as a scientific result. Mutations must
        # fail independently before a self-consistent score can be trusted.
        for field, value in [('truth', not data['routing'][0]['truth']), ('sample', 32768),
                             ('words_sha256', 'f'*64), ('action', None), ('point', True)]:
            changed = list(data['routing'])
            changed[0] = {**changed[0], field: value}
            with self.subTest(field=field), self.assertRaises(ValueError):
                validate_results.validate_rows(changed, data['trajectories'], gates, domain=FIXTURE_DOMAIN)
        with self.assertRaises(ValueError):
            validate_results.census(data['routing'][:-1])
        changed = list(data['trajectories'])
        changed[0] = {**changed[0], 'actuator': {'ticks': [9, 9], 'reached_cell': 1, 'phase_error': 0}}
        with self.assertRaises(ValueError):
            validate_results.validate_rows(data['routing'], changed, gates, domain=FIXTURE_DOMAIN)
        with tempfile.TemporaryDirectory(prefix='sh06-engineering-corpus-') as directory:
            store = artifacts.Store(Path(directory)/'payloads')
            for name in ('accounting.json', 'findings.json', 'instrument.json'):
                store.object(name, {'synthetic': True, 'credit': False})
            store.seal({'synthetic': True})
            self.assertTrue(all(not path.stat().st_mode & 0o222 for path in store.directory.iterdir()))
            with self.assertRaises(FileExistsError):
                store.object('findings.json', {'overwrite': True})
        check_budget()


if __name__ == '__main__':
    unittest.main()

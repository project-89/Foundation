"""Actual subprocess backend. No fallback or simulated model route."""
from pathlib import Path
import sys

from .process_harness import Worker
from . import wire


class Backend:
    def __init__(self, root, scratch, budget, model_python, model_directory):
        self.root, self.scratch, self.budget = Path(root), Path(scratch), budget
        self.workers, self.history = {}, []
        self.serial = 0
        self.model_history = []
        self.transformer = Worker([str(model_python), '-I', '-B',
            str(self.root/'experiments/lm_core/substrate_hybrid/sh06/model_worker.py'),
            '--model-dir', str(model_directory)], budget=budget, cwd=root,
            rss_limit=2*1024**3, stderr_path=self.scratch/'model.stderr', message_seconds=900)
        ready = self.transformer.ready
        wire.fields(ready, {'kind', 'parameters_sha256'})
        if ready['kind'] != 'ready' or type(ready['parameters_sha256']) is not str or len(ready['parameters_sha256']) != 64:
            raise ValueError('invalid model startup')
        self.parameters = ready['parameters_sha256']

    def start(self, arm, kind, checkpoint):
        if arm in self.workers:
            raise ValueError('duplicate active memory worker')
        self.serial += 1
        argv = [sys.executable, '-I', '-B',
                str(self.root/'experiments/lm_core/substrate_hybrid/sh06/memory_worker.py'),
                '--arm-kind', kind]
        restore = None
        if checkpoint is not None:
            argv.append('--restore-current')
            restore = {'kind': 'restore_current', 'bytes': checkpoint}
        worker = Worker(argv, budget=self.budget, cwd=self.root,
                        rss_limit=128*1024**2,
                        stderr_path=self.scratch/f'memory-{self.serial:04d}.stderr', restore=restore)
        self.workers[arm] = worker
        worker.segment = self.serial
        return {**worker.ready, 'pid': worker.process.pid, 'segment': worker.segment}

    def memory(self, arm, message):
        return self.workers[arm].exchange(message)

    def finish_memory(self, arm):
        worker = self.workers[arm]
        worker.finish()
        self.history.append({'arm': arm, 'segment': worker.segment,
                             **worker.accounting()})
        del self.workers[arm]

    def model(self, queries):
        response = self.transformer.exchange({'kind': 'infer', 'queries': queries})
        wire.fields(response, {'kind', 'parameters_sha256', 'results', 'seconds'})
        if response['kind'] != 'inference' or response['parameters_sha256'] != self.parameters:
            raise ValueError('model identity changed')
        if type(response['results']) is not list or len(response['results']) != len(queries):
            raise ValueError('model result count')
        for result in response['results']:
            wire.fields(result, {'action', 'scores'})
            if type(result['action']) is not bool or type(result['scores']) is not list or len(result['scores']) != 2:
                raise ValueError('model decision shape')
            if not all(type(x) is float for x in result['scores']):
                raise ValueError('model scores not floats')
            if result['action'] is not (result['scores'][1] > result['scores'][0]):
                raise ValueError('model decision differs from likelihoods')
        self.model_history.append({'queries': len(queries), 'seconds': response['seconds'],
                                   'parameters_sha256': response['parameters_sha256']})
        return response['results']

    def close(self):
        if self.workers:
            raise ValueError('memory workers still active at model close')
        response = self.transformer.exchange({'kind': 'close'})
        if response != {'kind': 'closed', 'parameters_sha256': self.parameters}:
            raise ValueError('model final parameter mismatch')
        self.transformer.finish()
        return {'parameters_before_sha256': self.parameters,
                'parameters_after_sha256': response['parameters_sha256'],
                'memory_segments': self.history, 'model': self.transformer.accounting(),
                'model_batches': self.model_history,
                'peak_observed_total_rss_bytes': self.budget.peak_observed_total_rss}

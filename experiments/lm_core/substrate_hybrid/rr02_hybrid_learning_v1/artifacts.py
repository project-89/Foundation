"""Exclusive bounded append-only payloads and final custody chain."""
import hashlib
import os
from pathlib import Path

from experiments.lm_core.substrate_hybrid.sh06 import wire

PAYLOADS = ('accounting.json', 'composition.jsonl', 'events.jsonl', 'findings.json',
            'inputs.jsonl', 'instrument.json', 'instrument_calls.jsonl', 'lineages.jsonl',
            'models.jsonl', 'readouts.jsonl', 'trajectories.jsonl')
MAX_FILE, MAX_TOTAL = 64*1024**2, 64*1024**2


class Store:
    def __init__(self, directory):
        self.directory = Path(directory)
        self.directory.mkdir(parents=True, exist_ok=False)
        self.streams = {}
        self.sizes = {}
        self.total = 0

    def append(self, name, value):
        name += '.jsonl'
        if name not in PAYLOADS or not name.endswith('.jsonl'):
            raise ValueError('undeclared event payload')
        raw = wire.stable(value)
        self._charge(name, len(raw))
        if name not in self.streams:
            self.streams[name] = (self.directory/name).open('xb')
        stream = self.streams[name]
        stream.write(raw)
        stream.flush()

    def _charge(self, name, length):
        if self.sizes.get(name, 0)+length > MAX_FILE or self.total+length > MAX_TOTAL:
            raise RuntimeError('scientific corpus byte ceiling')
        self.sizes[name] = self.sizes.get(name, 0)+length
        self.total += length

    def object(self, name, value):
        if name not in PAYLOADS and name not in ('result.json', 'output-manifest.json', 'COMPLETE.json'):
            raise ValueError('undeclared object payload')
        raw = wire.stable(value)
        self._charge(name, len(raw))
        with (self.directory/name).open('xb') as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        return {'path': name, 'sha256': hashlib.sha256(raw).hexdigest(), 'bytes': len(raw)}

    def finish_streams(self):
        # Empty canonical JSONL payloads are explicit for instrument-infeasible
        # outcomes. They never satisfy the full-run numerical census.
        for name in PAYLOADS:
            if name.endswith('.jsonl') and name not in self.streams:
                self.streams[name] = (self.directory/name).open('xb')
                self.sizes[name] = 0
        for stream in self.streams.values():
            if not stream.closed:
                stream.flush()
                os.fsync(stream.fileno())
                stream.close()

    def seal(self, identity):
        self.finish_streams()
        result = self.object('result.json', {'schema': 'rr02-result-custody-v1', 'credit': False,
            'identity': identity, 'status': 'execution_complete_unadjudicated', 'payloads': list(PAYLOADS)})
        files = []
        for name in sorted((*PAYLOADS, 'result.json')):
            path = self.directory/name
            raw = path.read_bytes()
            files.append({'path': name, 'sha256': hashlib.sha256(raw).hexdigest(), 'bytes': len(raw)})
        manifest = self.object('output-manifest.json', {'schema': 'rr02-output-manifest-v1',
            'credit': False, 'identity': identity, 'files': files, 'result_sha256': result['sha256']})
        self.object('COMPLETE.json', {'schema': 'rr02-complete-v1', 'credit': False,
            'identity': identity, 'result_sha256': result['sha256'],
            'output_manifest_sha256': manifest['sha256']})
        for path in self.directory.iterdir():
            os.chmod(path, 0o444)
        descriptor = os.open(self.directory, os.O_RDONLY)
        try:
            os.fsync(descriptor)
        finally:
            os.close(descriptor)

    def close_unsealed(self):
        for stream in self.streams.values():
            if not stream.closed:
                stream.flush()
                stream.close()

"""Bounded cooperative workers, with drained pipes and observed RSS accounting.

Polling measures resident memory, not an OS-enforced instantaneous peak bound.
All workers use separate process groups. No hostile-process sandbox is claimed.
"""
import os
from pathlib import Path
import selectors
import shutil
import subprocess
import time

from . import wire
from ..sh06_translation.process_control import stop_group, group_present


class Budget:
    def __init__(self, root, seconds=14400, min_free=20 * 1024**3,
                 total_rss=4 * 1024**3):
        self.root = Path(root)
        self.deadline = time.monotonic() + seconds
        self.min_free = min_free
        self.total_rss = total_rss
        self.workers = []
        self.next_poll = 0
        self.peak_observed_total_rss = 0

    def check(self):
        now = time.monotonic()
        if now >= self.deadline:
            raise TimeoutError("full run deadline")
        if now < self.next_poll:
            return
        self.next_poll = now + 0.5
        if shutil.disk_usage(self.root).free < self.min_free:
            raise RuntimeError("free disk floor")
        raw = subprocess.check_output(['/bin/ps', '-axo', 'pid=,pgid=,rss='],
                                      timeout=2, text=True)
        rows = [tuple(map(int, line.split())) for line in raw.splitlines()]
        total = sum(rss * 1024 for pid, _, rss in rows if pid == os.getpid())
        for worker in self.workers:
            if worker.closed:
                continue
            resident = sum(rss * 1024 for _, group, rss in rows
                           if group == worker.process.pid)
            worker.peak_observed_rss = max(worker.peak_observed_rss, resident)
            if resident > worker.rss_limit:
                raise RuntimeError("observed worker RSS ceiling")
            total += resident
        self.peak_observed_total_rss = max(self.peak_observed_total_rss, total)
        if total > self.total_rss:
            raise RuntimeError("observed total RSS ceiling")

    def cleanup(self):
        errors = []
        for worker in self.workers:
            if not worker.closed:
                try:
                    worker.abort()
                except Exception as error:
                    errors.append(type(error).__name__ + ': ' + str(error))
        if errors:
            raise RuntimeError('worker cleanup unconfirmed: ' + repr(errors))


class Worker:
    def __init__(self, argv, *, budget, cwd, rss_limit, stderr_path,
                 restore=None, message_seconds=120):
        self.budget = budget
        self.message_seconds = message_seconds
        self.rss_limit = rss_limit
        self.peak_observed_rss = 0
        self.closed = False
        self.stream_bytes = {'stdout': 0, 'stderr': 0}
        self.pending = bytearray()
        self.requests = 0
        self.stderr = Path(stderr_path).open('xb')
        environment = {key: os.environ[key] for key in
                       ('PATH', 'HOME', 'TMPDIR', 'LANG', 'LC_ALL', 'TZ')
                       if key in os.environ}
        environment.update(PYTHONNOUSERSITE='1', PYTHONDONTWRITEBYTECODE='1',
                           PYTHONHASHSEED='0', HF_HUB_OFFLINE='1',
                           TRANSFORMERS_OFFLINE='1', TOKENIZERS_PARALLELISM='false')
        try:
            self.process = subprocess.Popen(argv, cwd=cwd, env=environment,
                stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                stderr=subprocess.PIPE, start_new_session=True, bufsize=0)
        except BaseException:
            self.stderr.close()
            raise
        budget.workers.append(self)
        for stream in (self.process.stdin, self.process.stdout, self.process.stderr):
            os.set_blocking(stream.fileno(), False)
        self.ready = self.exchange(restore, startup=True)

    def exchange(self, message, *, startup=False):
        if self.closed:
            raise ValueError('closed worker')
        if self.pending:
            raise ValueError('unsolicited worker output')
        payload = b'' if message is None else wire.stable(message)
        if len(payload) > 2 * 589824 + 256:
            raise ValueError('oversized worker input')
        sent = 0
        deadline = min(self.budget.deadline, time.monotonic() + self.message_seconds)
        self.requests += int(not startup)
        with selectors.DefaultSelector() as selector:
            selector.register(self.process.stdout, selectors.EVENT_READ, 'stdout')
            selector.register(self.process.stderr, selectors.EVENT_READ, 'stderr')
            if payload:
                selector.register(self.process.stdin, selectors.EVENT_WRITE, 'stdin')
            while True:
                self.budget.check()
                if time.monotonic() >= deadline:
                    raise TimeoutError('worker response deadline')
                if b'\n' in self.pending and sent == len(payload):
                    raw, tail = self.pending.split(b'\n', 1)
                    if tail:
                        raise ValueError('multiple unsolicited worker responses')
                    self.pending.clear()
                    return wire.decode(bytes(raw) + b'\n', 65536)
                for key, _ in selector.select(min(0.1, max(0, deadline-time.monotonic()))):
                    if key.data == 'stdin':
                        count = os.write(key.fileobj.fileno(), payload[sent:sent+65536])
                        sent += count
                        if sent == len(payload):
                            selector.unregister(key.fileobj)
                        continue
                    chunk = os.read(key.fileobj.fileno(), 65536)
                    if not chunk:
                        selector.unregister(key.fileobj)
                        if key.data == 'stdout' and b'\n' not in self.pending:
                            raise EOFError('worker exited without complete response')
                        continue
                    self.stream_bytes[key.data] += len(chunk)
                    if self.stream_bytes[key.data] > 16 * 1024**2:
                        raise RuntimeError('worker stream ceiling')
                    if key.data == 'stderr':
                        self.stderr.write(chunk)
                        self.stderr.flush()
                    else:
                        self.pending.extend(chunk)
                        if len(self.pending) > 65536:
                            raise RuntimeError('worker response ceiling')

    def finish(self):
        """Graceful terminal response already read; drain both streams and reap."""
        deadline = min(self.budget.deadline, time.monotonic() + 10)
        self.process.stdin.close()
        with selectors.DefaultSelector() as selector:
            selector.register(self.process.stdout, selectors.EVENT_READ, 'stdout')
            selector.register(self.process.stderr, selectors.EVENT_READ, 'stderr')
            while selector.get_map():
                self.budget.check()
                if time.monotonic() >= deadline:
                    raise TimeoutError('worker graceful close deadline')
                for key, _ in selector.select(0.05):
                    chunk = os.read(key.fileobj.fileno(), 65536)
                    if not chunk:
                        selector.unregister(key.fileobj)
                        continue
                    self.stream_bytes[key.data] += len(chunk)
                    if self.stream_bytes[key.data] > 16 * 1024**2:
                        raise RuntimeError('worker terminal stream ceiling')
                    if key.data == 'stdout':
                        raise ValueError('unexpected trailing worker response')
                    self.stderr.write(chunk)
        code = self.process.wait(timeout=max(0.001, deadline-time.monotonic()))
        if code != 0 or group_present(self.process.pid):
            raise RuntimeError('worker did not exit cleanly and quiesce')
        self._closed()

    def abort(self):
        stop_group(self.process)
        self._closed()

    def _closed(self):
        self.closed = True
        for stream in (self.process.stdin, self.process.stdout, self.process.stderr, self.stderr):
            stream.close()

    def accounting(self):
        return {'pid': self.process.pid, 'closed': self.closed,
                'exit_code': self.process.returncode, 'requests': self.requests,
                'stream_bytes': dict(self.stream_bytes),
                'peak_observed_rss_bytes': self.peak_observed_rss,
                'rss_measurement': 'process-group RSS polling approximately every0.5seconds; not a hard instantaneous peak bound'}

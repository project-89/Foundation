"""Exclusive append-only pilot evidence, with reserved terminal-accounting space."""
import hashlib
import os
from pathlib import Path
from contextlib import contextmanager, redirect_stdout, redirect_stderr

from experiments.lm_core.substrate_hybrid.rr03_b2_semantic_memory_v1 import schema as S

STREAMS = ("models", "model_responses", "opportunities", "operations", "scores", "mission_failures")
OBJECTS = ("inputs.json", "runtime.json", "model_accounting.json", "summary.json", "accounting.json")
PAYLOAD_LIMIT = 480 * 1024**2
TOTAL_LIMIT = 512 * 1024**2


def identity(path):
    digest = hashlib.sha256()
    size = 0
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024**2), b""):
            size += len(chunk)
            digest.update(chunk)
    return {"bytes": size, "sha256": digest.hexdigest()}


class Store:
    def __init__(self, directory):
        self.directory = Path(directory)
        if any(p.is_symlink() for p in (self.directory, *self.directory.parents)):
            raise ValueError("output symlink boundary")
        self.directory.mkdir(parents=True, exist_ok=False)
        self.streams = {}
        self.total = 0
        self.captures = {}

    @contextmanager
    def capture(self):
        # The unchanged B2 supervisor mirrors raw worker responses. Capture them
        # as paid evidence instead of exhausting the native diagnostic stream.
        for name in ("stdout", "stderr"):
            if name not in self.captures:
                self.captures[name] = Capture(self, self.directory / ("memory_" + name + ".log"))
        span = {name + "_start": output.size for name, output in self.captures.items()}
        try:
            with redirect_stdout(self.captures["stdout"]), redirect_stderr(self.captures["stderr"]):
                yield span
        finally:
            span.update({name + "_end": output.size for name, output in self.captures.items()})

    def _charge(self, raw, terminal=False):
        limit = TOTAL_LIMIT - 16 * 1024**2 if terminal else PAYLOAD_LIMIT
        if self.total + len(raw) > limit:
            raise RuntimeError("pilot evidence byte ceiling")
        self.total += len(raw)

    def append(self, name, value):
        if name not in STREAMS:
            raise ValueError("undeclared event stream")
        raw = S.canonical(value) + b"\n"
        self._charge(raw)
        if name not in self.streams:
            self.streams[name] = (self.directory / (name + ".jsonl")).open("xb")
        self.streams[name].write(raw)
        self.streams[name].flush()

    def object(self, name, value, terminal=False):
        if name not in OBJECTS + ("manifest.json",):
            raise ValueError("undeclared object")
        raw = S.canonical(value) + b"\n"
        self._charge(raw, terminal)
        with (self.directory / name).open("xb") as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())

    def close(self):
        for name in STREAMS:
            if name not in self.streams:
                self.streams[name] = (self.directory / (name + ".jsonl")).open("xb")
        for stream in self.streams.values():
            if not stream.closed:
                stream.flush()
                os.fsync(stream.fileno())
                stream.close()
        for output in self.captures.values():
            output.stream.flush()
            os.fsync(output.stream.fileno())
            output.stream.close()

    def seal(self, status, source):
        self.close()
        files = []
        for path in sorted(self.directory.rglob("*")):
            if path.is_symlink():
                raise ValueError("result symlink")
            if path.is_file():
                files.append({"path": str(path.relative_to(self.directory)), **identity(path)})
        if sum(row["bytes"] for row in files) > TOTAL_LIMIT - 1024**2:
            raise ValueError("total evidence plus worker streams exceeds ceiling")
        self.object("manifest.json", {"credit": False, "status": status, "source": source,
                                      "files": files}, terminal=True)


class Capture:
    def __init__(self, store, path):
        self.store = store
        self.stream = path.open("xb")
        self.size = 0
        self.buffer = self

    def write(self, value):
        raw = value.encode("utf-8") if isinstance(value, str) else value
        self.store._charge(raw)
        self.stream.write(raw)
        self.size += len(raw)
        return len(value)

    def flush(self):
        self.stream.flush()

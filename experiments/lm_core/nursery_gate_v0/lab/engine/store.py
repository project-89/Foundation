"""The run store. One directory per run, one subdirectory per organism (track) the run followed.

runs/<run id>/manifest.json            what was run (target, arguments, code version), status, tracks, results
runs/<run id>/t<k>/organism.json       the track's static facts: body, physics, world (cue and action codes, rule, sets),
                                       the coupling index (the masked upper-triangle pairs a snapshot stores)
runs/<run id>/t<k>/frames.bin          fixed-size FRAME records: the organism clock, the protocol phase and mode, and all
                                       64 complex states as float16 (re, im) pairs
runs/<run id>/t<k>/segments.jsonl      one line per substrate call: start, length, phase, the clamp (cue, mask,
                                       strength), the nudge, the excitability offsets per register
runs/<run id>/t<k>/events.jsonl        reads, writes, routing, episodes (with their observables), revisions, restarts
runs/<run id>/t<k>/couplings.bin       complex64 snapshots of C on the coupling index, one per change
runs/<run id>/t<k>/couplings.jsonl     the snapshot index: number, clock, frame, episode, reason
Writers flush at every episode, so a live reader can follow a run while it is recorded.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import time

import numpy as np

from . import RUNS

FRAME = np.dtype([("t", "<u4"), ("phase", "u1"), ("mode", "u1"), ("res", "<u2"), ("w", "<f2", (128,))])
PHASES = ("free", "gap", "race", "recall", "beat", "read", "learn+", "learn-", "rest", "clamp", "learn")
PHASE_ID = {p: i for i, p in enumerate(PHASES)}
MODES = ("", "train", "eval", "observe", "play", "practice")
MODE_ID = {m: i for i, m in enumerate(MODES)}


def _now():
    return time.strftime("%Y-%m-%dT%H:%M:%S")


def _slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:48] or "run"


def _write_json(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(obj, f, indent=1, default=_jsonable)
    os.replace(tmp, path)


def _jsonable(o):
    if isinstance(o, np.integer):
        return int(o)
    if isinstance(o, np.floating):
        return float(o)
    if isinstance(o, np.ndarray):
        return o.tolist()
    if isinstance(o, (set, tuple)):
        return list(o)
    if isinstance(o, complex):
        return [o.real, o.imag]
    return str(o)


def dumps(obj) -> str:
    return json.dumps(obj, default=_jsonable, separators=(",", ":"))


def pack_frames(t, phase, mode, w) -> np.ndarray:
    """t (n,), phase (n,), mode (n,), w (n, 64) complex -> FRAME records."""
    n = len(t)
    rec = np.zeros(n, dtype=FRAME)
    rec["t"], rec["phase"], rec["mode"] = t, phase, mode
    x = np.empty((n, 128), dtype=np.float32)
    x[:, 0::2], x[:, 1::2] = w.real, w.imag
    rec["w"] = x.astype(np.float16)
    return rec


class TrackWriter:
    def __init__(self, run, k: int, meta: dict):
        self.run, self.k = run, k
        self.dir = os.path.join(run.dir, f"t{k}")
        os.makedirs(self.dir, exist_ok=True)
        _write_json(os.path.join(self.dir, "organism.json"), meta)
        self._frames = open(os.path.join(self.dir, "frames.bin"), "ab")
        self._segments = open(os.path.join(self.dir, "segments.jsonl"), "a")
        self._events = open(os.path.join(self.dir, "events.jsonl"), "a")
        self._cbin = open(os.path.join(self.dir, "couplings.bin"), "ab")
        self._cidx = open(os.path.join(self.dir, "couplings.jsonl"), "a")
        self.n_frames = self.n_segments = self.n_events = self.n_couplings = self.n_episodes = 0
        self.t_end = 0

    def frames(self, rec: np.ndarray):
        if len(rec):
            self._frames.write(rec.tobytes())
            self.n_frames += len(rec)
            self.t_end = int(rec["t"][-1])

    def segment(self, d: dict):
        self._segments.write(dumps(d) + "\n")
        self.n_segments += 1

    def event(self, d: dict):
        self._events.write(dumps(d) + "\n")
        self.n_events += 1
        if d.get("ev") == "episode":
            self.n_episodes += 1

    def coupling(self, values: np.ndarray, info: dict) -> int:
        self._cbin.write(np.ascontiguousarray(values, dtype=np.complex64).tobytes())
        info = dict(info, i=self.n_couplings)
        self._cidx.write(dumps(info) + "\n")
        self.n_couplings += 1
        return info["i"]

    def flush(self):
        for f in (self._frames, self._segments, self._events, self._cbin, self._cidx):
            f.flush()

    def close(self):
        self.flush()
        for f in (self._frames, self._segments, self._events, self._cbin, self._cidx):
            f.close()

    def summary(self) -> dict:
        return {"frames": self.n_frames, "segments": self.n_segments, "events": self.n_events,
                "couplings": self.n_couplings, "episodes": self.n_episodes, "t_end": self.t_end}


class RunWriter:
    def __init__(self, title: str, kind: str = "protocol", source: dict | None = None, stride: int = 10,
                 tags=(), notes: str = "", run_id: str | None = None):
        os.makedirs(RUNS, exist_ok=True)
        self.id = run_id or f"{time.strftime('%Y%m%d-%H%M%S')}-{_slug(title)}"
        self.dir = os.path.join(RUNS, self.id)
        os.makedirs(self.dir, exist_ok=True)
        self.tracks: list[TrackWriter] = []
        self.manifest = {"id": self.id, "title": title, "kind": kind, "created": _now(), "updated": _now(),
                         "status": "running", "pid": os.getpid(), "stride": stride, "source": source or {},
                         "tags": list(tags), "notes": notes, "tracks": [], "results": None, "progress": None,
                         "frame_dtype": {"names": list(FRAME.names), "itemsize": FRAME.itemsize},
                         "phases": list(PHASES), "modes": list(MODES)}
        self.save()

    def track(self, label: str, meta: dict) -> TrackWriter:
        tw = TrackWriter(self, len(self.tracks), meta)
        self.tracks.append(tw)
        self.manifest["tracks"].append({"k": tw.k, "label": label, **{k: meta.get(k) for k in ("variant", "seed", "tag")}})
        self.save()
        return tw

    def save(self):
        for i, tw in enumerate(self.tracks):
            self.manifest["tracks"][i].update(tw.summary())
        self.manifest["updated"] = _now()
        _write_json(os.path.join(self.dir, "manifest.json"), self.manifest)

    def update(self, **kw):
        self.manifest.update(kw)
        self.save()

    def flush(self):
        for tw in self.tracks:
            tw.flush()
        self.save()

    def close_or_discard(self, status="complete"):
        """Close the run, or remove it if it recorded nothing (a live session nobody played with)."""
        if all(tw.n_episodes == 0 and tw.n_frames == 0 for tw in self.tracks):
            for tw in self.tracks:
                tw.close()
            shutil.rmtree(self.dir, ignore_errors=True)
            return None
        self.close(status)
        return self.id

    def close(self, status="complete", results=None, error=None):
        for tw in self.tracks:
            tw.close()
        self.manifest["status"] = status
        if results is not None:
            self.manifest["results"] = results
        if error:
            self.manifest["error"] = error
        self.manifest["pid"] = None
        self.save()


# ---------------------------------------------------------------- reading
def run_dir(run_id: str) -> str:
    d = os.path.realpath(os.path.join(RUNS, run_id))
    if not d.startswith(os.path.realpath(RUNS) + os.sep) or not os.path.isdir(d):
        raise FileNotFoundError(run_id)
    return d


def _alive(pid) -> bool:
    if not pid:
        return False
    try:
        os.kill(int(pid), 0)
        return True
    except (OSError, ValueError):
        return False


def manifest(run_id: str) -> dict:
    m = json.load(open(os.path.join(run_dir(run_id), "manifest.json")))
    if m.get("status") == "running" and not _alive(m.get("pid")):
        m["status"] = "interrupted"
    for t in m.get("tracks", []):                   # the frame count is the file's, even between manifest saves
        p = os.path.join(run_dir(run_id), f"t{t['k']}", "frames.bin")
        if os.path.exists(p):
            t["frames"] = os.path.getsize(p) // FRAME.itemsize
    return m


def list_runs() -> list[dict]:
    if not os.path.isdir(RUNS):
        return []
    out = []
    for name in os.listdir(RUNS):
        p = os.path.join(RUNS, name, "manifest.json")
        if os.path.exists(p):
            try:
                out.append(manifest(name))
            except Exception:                                   # noqa: BLE001  (a half-written run is skipped)
                continue
    out.sort(key=lambda m: m.get("created", ""), reverse=True)
    return out


def track_path(run_id: str, k: int, name: str) -> str:
    return os.path.join(run_dir(run_id), f"t{int(k)}", name)


def organism(run_id: str, k: int) -> dict:
    return json.load(open(track_path(run_id, k, "organism.json")))


def n_frames(run_id: str, k: int) -> int:
    p = track_path(run_id, k, "frames.bin")
    return os.path.getsize(p) // FRAME.itemsize if os.path.exists(p) else 0


def frames_bytes(run_id: str, k: int, start: int, count: int) -> bytes:
    p = track_path(run_id, k, "frames.bin")
    with open(p, "rb") as f:
        f.seek(max(start, 0) * FRAME.itemsize)
        data = f.read(max(count, 0) * FRAME.itemsize)
    return data[: len(data) - len(data) % FRAME.itemsize]


def frames(run_id: str, k: int, start: int = 0, count: int | None = None) -> np.ndarray:
    n = n_frames(run_id, k)
    count = n - start if count is None else count
    return np.frombuffer(frames_bytes(run_id, k, start, count), dtype=FRAME)


def read_jsonl(path: str, start: int = 0, limit: int | None = None) -> list[dict]:
    out = []
    if not os.path.exists(path):
        return out
    with open(path) as f:
        for i, line in enumerate(f):
            if i < start:
                continue
            if limit is not None and len(out) >= limit:
                break
            line = line.strip()
            if line:
                try:
                    out.append(json.loads(line))
                except json.JSONDecodeError:                    # a line being written
                    break
    return out


def couplings_bytes(run_id: str, k: int, i: int, n_entries: int) -> bytes:
    size = n_entries * 8
    with open(track_path(run_id, k, "couplings.bin"), "rb") as f:
        f.seek(int(i) * size)
        return f.read(size)


def delete_run(run_id: str):
    m = manifest(run_id)
    if m.get("status") == "running":
        raise RuntimeError("the run is still recording")
    shutil.rmtree(run_dir(run_id))


def set_meta(run_id: str, **kw):
    p = os.path.join(run_dir(run_id), "manifest.json")
    m = json.load(open(p))
    for k in ("title", "notes", "tags", "starred"):
        if k in kw:
            m[k] = kw[k]
    _write_json(p, m)
    return m

"""
Stage 4 Live 3D Observatory FastAPI + WebSocket Server (`d418_server.py`).

Serves the read-only `d414_resonant_amoeba_observatory/web/` Three.js + Canvas frontend
on default port `18418` (`127.0.0.1`), backed by `D418ObservatoryAdapter` (genuine
tabula-rasa online +/-beta Boltzmann EP learning, rim proprioception, chiral curl,
live `move_goal`, `flip_entity`, `flip_all_green_red`, and immortal homeostasis).

Zero edits to `d414_resonant_amoeba_observatory/`. Zero bare `assert` statements.
"""
from __future__ import annotations

import os
import sys

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"

from pathlib import Path

_STUDY_DIR = Path(__file__).resolve().parent
os.environ.setdefault("NUMBA_CACHE_DIR", str(_STUDY_DIR / ".numba_cache"))
if str(_STUDY_DIR) not in sys.path:
    sys.path.insert(0, str(_STUDY_DIR))

import argparse
import asyncio
from contextlib import asynccontextmanager
import json
import logging
import math
from typing import Any
import urllib.parse

from fastapi import FastAPI, Request, Response, WebSocket
from fastapi.responses import JSONResponse, PlainTextResponse
from fastapi.staticfiles import StaticFiles
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.websockets import WebSocketDisconnect
import uvicorn

from d418_observatory import (
    D418ObservatoryAdapter,
    JsonlReplayAdapter,
    MAX_SEED,
    ObservatoryAdapter,
    TrajectoryRecorder,
    _is_finite_number,
    _reject_non_finite_json,
    _require,
    _safe_repr,
    build_sample_trajectory,
    resolve_recording_path,
)

# Strictly read-only reference to d414's untouched web frontend!
D414_WEB_DIR = (_STUDY_DIR.parent / "d414_resonant_amoeba_observatory" / "web").resolve()
_LOGGER = logging.getLogger(__name__)
ALLOWED_LOCAL_HOSTS = frozenset({"127.0.0.1", "localhost", "::1"})
MAX_JSON_BODY_BYTES = 10 * 1024 * 1024
MAX_WS_MSG_BYTES = 10 * 1024 * 1024


class _UnsupportedMediaTypeError(ValueError):
    """Raised when a JSON endpoint receives a non-JSON Content-Type."""


class _PayloadTooLargeError(ValueError):
    """Raised when a request payload exceeds MAX_JSON_BODY_BYTES."""


def _extract_hostname(host_header: str) -> str | None:
    text = host_header.strip().lower()
    if not text or any(c.isspace() for c in text) or "@" in text or "/" in text:
        return None
    if text.startswith("["):
        end = text.find("]")
        if end == -1:
            return None
        host = text[1:end]
        rest = text[end + 1 :]
        if rest and (not rest.startswith(":") or not rest[1:].isdigit()):
            return None
        return host
    if ":" in text:
        host, port = text.split(":", 1)
        if not port.isdigit():
            return None
        return host
    return text


def _is_valid_host_header(host_header: str | None) -> bool:
    if not host_header:
        return False
    return _extract_hostname(host_header) in ALLOWED_LOCAL_HOSTS


def _is_valid_origin_header(origin_header: str | None) -> bool:
    if origin_header is None:
        return True
    stripped = origin_header.strip()
    if not stripped or stripped.lower() == "null":
        return False
    parsed = urllib.parse.urlparse(stripped)
    if parsed.scheme.lower() not in ("http", "https") or not parsed.hostname:
        return False
    return parsed.hostname.lower() in ALLOWED_LOCAL_HOSTS


def _is_json_content_type(request: Request) -> bool:
    ctype = request.headers.get("content-type", "").split(";")[0].strip().lower()
    return ctype == "application/json"


def _parse_non_bool_int(
    val: Any,
    name: str,
    *,
    min_val: int | None = None,
    max_val: int | None = None,
) -> int:
    if isinstance(val, bool) or not isinstance(val, int) or not _is_finite_number(val):
        raise ValueError(f"{name} must be a finite integer, got {_safe_repr(val)}")
    iv = int(val)
    if min_val is not None and iv < min_val:
        raise ValueError(f"{name} must be >= {min_val}, got {iv}")
    if max_val is not None and iv > max_val:
        raise ValueError(f"{name} must be <= {max_val}, got {iv}")
    return iv


async def _parse_json_body(request: Request) -> Any:
    if not _is_json_content_type(request):
        raise _UnsupportedMediaTypeError("Content-Type must be application/json")
    cl_hdr = request.headers.get("content-length")
    if cl_hdr is not None:
        try:
            cl_val = int(cl_hdr.strip())
        except ValueError as exc:
            raise ValueError(f"Invalid Content-Length header: {cl_hdr!r}") from exc
        if cl_val > MAX_JSON_BODY_BYTES:
            raise _PayloadTooLargeError(f"Content-Length exceeds {MAX_JSON_BODY_BYTES} bytes")
    raw = await request.body()
    if len(raw) > MAX_JSON_BODY_BYTES:
        raise _PayloadTooLargeError(f"Request body exceeds {MAX_JSON_BODY_BYTES} bytes")
    return json.loads(raw.decode("utf-8"), parse_constant=_reject_non_finite_json)


class NoCacheMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next: Any) -> Response:
        if not _is_valid_host_header(request.headers.get("host")):
            return JSONResponse({"detail": "Forbidden Host header"}, status_code=403)
        if not _is_valid_origin_header(request.headers.get("origin")):
            return JSONResponse({"detail": "Forbidden Origin header"}, status_code=403)
        response = await call_next(request)
        path = request.url.path
        if path == "/" or path.startswith("/api/") or path.endswith((".html", ".js", ".mjs", ".css")):
            response.headers["Cache-Control"] = "no-cache"
        return response


class ServerState:
    def __init__(
        self,
        seed: int = 41811,
        fps: float = 12.0,
        replay_path: str | None = None,
        record_path: str | None = None,
        start_paused: bool = False,
        adapter: ObservatoryAdapter | None = None,
    ) -> None:
        self.lock = asyncio.Lock()
        self.fps = float(fps)
        self.live_adapter: ObservatoryAdapter = adapter if adapter is not None else D418ObservatoryAdapter(seed=seed)
        if replay_path:
            safe_replay = resolve_recording_path(replay_path)
            self.active_adapter: ObservatoryAdapter = JsonlReplayAdapter.from_jsonl_path(safe_replay)
        else:
            self.active_adapter = self.live_adapter
        if start_paused:
            self.active_adapter.apply_intervention("pause", {})
        safe_record = resolve_recording_path(record_path) if record_path else None
        self.recorder = TrajectoryRecorder(maxlen=600, out_path=safe_record)
        self.clients: set[WebSocket] = set()
        self.client_locks: dict[WebSocket, asyncio.Lock] = {}
        self.step_accum: float = 0.0
        self._ticker_task: asyncio.Task[None] | None = None

    def enrich_frame(self, frame: dict[str, Any]) -> dict[str, Any]:
        rec_status = self.recorder.status()
        replay_block = dict(frame.get("replay", {}))
        replay_block["recording"] = bool(rec_status["recording"])
        replay_block["recorded_frames"] = int(rec_status["recorded_frames"])
        frame["replay"] = replay_block
        if isinstance(frame.get("telemetry"), dict):
            frame["telemetry"]["replay"] = replay_block
        return frame

    def build_health(self) -> dict[str, Any]:
        health = self.active_adapter.get_health()
        rec_status = self.recorder.status()
        replay_block = dict(health.get("replay", {}))
        replay_block["recording"] = bool(rec_status["recording"])
        replay_block["recorded_frames"] = int(rec_status["recorded_frames"])
        health["replay"] = replay_block
        return health


async def _send_ws_text(state: ServerState, ws: WebSocket, text: str) -> bool:
    lock = state.client_locks.get(ws)
    if lock is None:
        return False
    async with lock:
        if ws not in state.clients:
            return False
        try:
            await asyncio.wait_for(ws.send_text(text), timeout=1.5)
            return True
        except Exception:
            state.clients.discard(ws)
            state.client_locks.pop(ws, None)
            return False


async def _broadcast_text(state: ServerState, text: str, skip: WebSocket | None = None) -> None:
    if not state.clients:
        return
    targets = [ws for ws in list(state.clients) if ws is not skip]
    if targets:
        await asyncio.gather(*(_send_ws_text(state, ws, text) for ws in targets), return_exceptions=True)


async def _sim_loop(state: ServerState) -> None:
    loop = asyncio.get_running_loop()
    tick_dt = 1.0 / max(1.0, state.fps)
    paused_tick = 0
    while True:
        t0 = loop.time()
        try:
            should_broadcast = bool(state.clients)
            frame: dict[str, Any] | None = None
            async with state.lock:
                if not state.active_adapter.paused:
                    paused_tick = 0
                    state.step_accum += float(state.active_adapter.speed)
                    n_steps = min(16, int(state.step_accum))
                    if n_steps >= 1:
                        state.step_accum -= n_steps
                        frame = await loop.run_in_executor(None, state.active_adapter.step, n_steps)
                        if state.active_adapter.source_mode == "live":
                            try:
                                state.recorder.record_frame(frame)
                            except OSError as exc:
                                _LOGGER.warning("Failed to record frame in _sim_loop: %s", exc)
                    elif should_broadcast:
                        frame = state.active_adapter.get_observatory_frame()
                else:
                    paused_tick += 1
                    if should_broadcast and (paused_tick % 3 == 1):
                        frame = state.active_adapter.get_observatory_frame()
                    else:
                        should_broadcast = False
                if frame is not None and should_broadcast:
                    frame = state.enrich_frame(frame)
            if should_broadcast and frame is not None:
                payload = json.dumps({"type": "snapshot", **frame}, separators=(",", ":"), allow_nan=False)
                await _broadcast_text(state, payload)
        except asyncio.CancelledError:
            raise
        except Exception:
            _LOGGER.exception("Unhandled exception in _sim_loop")
        elapsed = loop.time() - t0
        await asyncio.sleep(max(0.004, tick_dt - elapsed))


def create_app(
    seed: int = 41811,
    fps: float = 12.0,
    replay_path: str | None = None,
    record_path: str | None = None,
    start_paused: bool = False,
    adapter: ObservatoryAdapter | None = None,
) -> FastAPI:
    _require(D414_WEB_DIR.is_dir(), f"Missing read-only d414 web directory: {D414_WEB_DIR}")
    state = ServerState(
        seed=seed,
        fps=fps,
        replay_path=replay_path,
        record_path=record_path,
        start_paused=start_paused,
        adapter=adapter,
    )

    @asynccontextmanager
    async def lifespan(_app: FastAPI):
        state._ticker_task = asyncio.create_task(_sim_loop(state))
        try:
            yield
        finally:
            if state._ticker_task is not None:
                state._ticker_task.cancel()
                await asyncio.gather(state._ticker_task, return_exceptions=True)
            for ws in list(state.clients):
                try:
                    await ws.close()
                except Exception:
                    pass
            state.clients.clear()

    app = FastAPI(title="Stage 4 Living Amoeba Observatory (d418)", lifespan=lifespan)
    app.state.observatory = state
    app.add_middleware(NoCacheMiddleware)

    @app.get("/favicon.ico")
    async def favicon() -> Response:
        return Response(status_code=204)

    @app.get("/api/health")
    async def api_health() -> JSONResponse:
        async with state.lock:
            data = state.build_health()
        return JSONResponse(data)

    @app.get("/api/snapshot")
    async def api_snapshot() -> JSONResponse:
        async with state.lock:
            frame = state.enrich_frame(state.active_adapter.get_observatory_frame())
        return JSONResponse(frame)

    @app.post("/api/replay/load")
    async def api_replay_load(request: Request) -> JSONResponse:
        try:
            body = await _parse_json_body(request)
        except _UnsupportedMediaTypeError as exc:
            return JSONResponse({"detail": str(exc)}, status_code=415)
        except _PayloadTooLargeError as exc:
            return JSONResponse({"detail": str(exc)}, status_code=413)
        except (Exception, RecursionError) as exc:
            return JSONResponse({"detail": f"Invalid JSON body: {exc}"}, status_code=400)
        if not isinstance(body, dict):
            return JSONResponse({"detail": "Request body must be a JSON object"}, status_code=400)

        try:
            label = body.get("label")
            if label is not None and not isinstance(label, str):
                raise ValueError("label must be a string or null")
            if body.get("sample"):
                s_seed = _parse_non_bool_int(body["seed"], "seed", min_val=0, max_val=MAX_SEED) if "seed" in body else int(state.live_adapter.seed)
                s_steps = _parse_non_bool_int(body["steps"], "steps", min_val=1, max_val=500) if "steps" in body else 40
                loop = asyncio.get_running_loop()
                frames = await loop.run_in_executor(None, build_sample_trajectory, s_seed, s_steps)
                replay_adapter = JsonlReplayAdapter.from_frames(frames, path_label=f"d418_sample_seed_{s_seed}.jsonl")
            elif isinstance(body.get("frames"), list):
                replay_adapter = JsonlReplayAdapter.from_frames(body["frames"], path_label=label)
            elif isinstance(body.get("jsonl_text"), str):
                replay_adapter = JsonlReplayAdapter.from_jsonl_text(body["jsonl_text"], path_label=label)
            elif isinstance(body.get("path"), str):
                p = resolve_recording_path(body["path"])
                if not p.is_file():
                    return JSONResponse({"detail": f"Replay file not found: {p}"}, status_code=404)
                replay_adapter = JsonlReplayAdapter.from_jsonl_path(p)
            else:
                return JSONResponse({"detail": "Provide 'path', 'jsonl_text', 'frames', or 'sample': true"}, status_code=400)
        except (ValueError, KeyError, TypeError, OverflowError, OSError, RecursionError) as exc:
            return JSONResponse({"detail": str(exc)}, status_code=400)

        async with state.lock:
            state.active_adapter = replay_adapter
            state.step_accum = 0.0
            frame = state.enrich_frame(state.active_adapter.get_observatory_frame())
            payload = json.dumps({"type": "snapshot", **frame}, separators=(",", ":"), allow_nan=False)
        await _broadcast_text(state, payload)
        return JSONResponse({
            "ok": True,
            "source_mode": "replay",
            "total": len(replay_adapter.frames),
            "index": replay_adapter.index,
            "organism_id": replay_adapter.organism_id,
        })

    @app.post("/api/replay/exit")
    async def api_replay_exit(request: Request) -> JSONResponse:
        if not _is_json_content_type(request):
            return JSONResponse({"detail": "Content-Type must be application/json"}, status_code=415)
        async with state.lock:
            state.active_adapter = state.live_adapter
            state.step_accum = 0.0
            frame = state.enrich_frame(state.active_adapter.get_observatory_frame())
            payload = json.dumps({"type": "snapshot", **frame}, separators=(",", ":"), allow_nan=False)
        await _broadcast_text(state, payload)
        return JSONResponse({"ok": True, "source_mode": "live"})

    @app.post("/api/replay/record")
    async def api_replay_record(request: Request) -> JSONResponse:
        try:
            body = await _parse_json_body(request)
        except _UnsupportedMediaTypeError as exc:
            return JSONResponse({"detail": str(exc)}, status_code=415)
        except _PayloadTooLargeError as exc:
            return JSONResponse({"detail": str(exc)}, status_code=413)
        except (Exception, RecursionError) as exc:
            return JSONResponse({"detail": f"Invalid JSON body: {exc}"}, status_code=400)
        if not isinstance(body, dict):
            return JSONResponse({"detail": "Request body must be a JSON object"}, status_code=400)
        action = body.get("action", "status")
        if not isinstance(action, str):
            return JSONResponse({"detail": "action must be a string"}, status_code=400)
        rec_path = body.get("path", None)
        if rec_path is not None and (not isinstance(rec_path, str) or not rec_path.strip()):
            return JSONResponse({"detail": "path must be a non-empty string or null"}, status_code=400)
        async with state.lock:
            try:
                if action == "start":
                    safe_rec = resolve_recording_path(rec_path) if rec_path is not None else None
                    state.recorder.start(out_path=safe_rec)
                elif action == "stop":
                    state.recorder.stop()
                elif action == "clear":
                    state.recorder.clear()
                elif action != "status":
                    return JSONResponse({"detail": f"Unknown record action: {action!r}"}, status_code=400)
            except (ValueError, KeyError, TypeError, OverflowError, OSError) as exc:
                return JSONResponse({"detail": str(exc)}, status_code=400)
            status = state.recorder.status()
        return JSONResponse({"ok": True, **status})

    @app.get("/api/replay/export")
    async def api_replay_export(request: Request, sample: int = 0) -> Response:
        sfs = request.headers.get("sec-fetch-site")
        if sfs is not None and sfs.strip().lower() not in ("same-origin", "none"):
            return JSONResponse({"detail": "Cross-site replay export forbidden"}, status_code=403)
        async with state.lock:
            text = state.recorder.to_jsonl_text()
            live_seed = state.live_adapter.seed
        if sample or not text:
            loop = asyncio.get_running_loop()
            frames = await loop.run_in_executor(None, build_sample_trajectory, live_seed, 20)
            text = "\n".join(json.dumps(rec, separators=(",", ":"), allow_nan=False) for rec in frames) + "\n"
        return PlainTextResponse(
            text,
            media_type="application/x-ndjson",
            headers={"Content-Disposition": 'attachment; filename="d418_observatory_trajectory.jsonl"'},
        )

    @app.api_route(
        "/api/{rest:path}",
        methods=["GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS", "HEAD"],
    )
    async def api_not_found(rest: str) -> JSONResponse:
        return JSONResponse({"detail": f"API endpoint not found: /api/{rest}"}, status_code=404)

    @app.websocket("/ws")
    async def ws_endpoint(ws: WebSocket) -> None:
        if not _is_valid_host_header(ws.headers.get("host")) or not _is_valid_origin_header(ws.headers.get("origin")):
            await ws.close(code=1008)
            return
        await ws.accept()
        client_lock = asyncio.Lock()
        state.client_locks[ws] = client_lock
        loop = asyncio.get_running_loop()
        try:
            async with client_lock:
                async with state.lock:
                    init_frame = state.enrich_frame(state.active_adapter.get_observatory_frame())
                    state.clients.add(ws)
                init_text = json.dumps({"type": "snapshot", **init_frame}, separators=(",", ":"), allow_nan=False)
                try:
                    await asyncio.wait_for(ws.send_text(init_text), timeout=1.5)
                except Exception:
                    state.clients.discard(ws)
                    state.client_locks.pop(ws, None)
                    return

            while True:
                raw_msg = await ws.receive()
                if raw_msg.get("type") == "websocket.disconnect":
                    break
                if raw_msg.get("text") is not None:
                    text = str(raw_msg["text"])
                elif raw_msg.get("bytes") is not None:
                    try:
                        text = bytes(raw_msg["bytes"]).decode("utf-8")
                    except UnicodeDecodeError:
                        await _send_ws_text(state, ws, json.dumps({"type": "error", "error": "invalid_utf8"}, allow_nan=False))
                        continue
                else:
                    continue
                if len(text.encode("utf-8")) > MAX_WS_MSG_BYTES:
                    await _send_ws_text(state, ws, json.dumps({"type": "error", "error": "payload_too_large"}, allow_nan=False))
                    continue
                if not text.strip():
                    await _send_ws_text(state, ws, json.dumps({"type": "error", "error": "empty_message"}, allow_nan=False))
                    continue
                try:
                    payload = json.loads(text, parse_constant=_reject_non_finite_json)
                except (json.JSONDecodeError, ValueError, RecursionError):
                    await _send_ws_text(state, ws, json.dumps({"type": "error", "error": "invalid_json"}, allow_nan=False))
                    continue
                if not isinstance(payload, dict) or not isinstance(payload.get("cmd"), str):
                    await _send_ws_text(state, ws, json.dumps({"type": "error", "error": "invalid_command_payload"}, allow_nan=False))
                    continue

                cmd = str(payload["cmd"])
                try:
                    if cmd == "load_replay":
                        label = payload.get("label")
                        if label is not None and not isinstance(label, str):
                            raise ValueError("label must be a string or null")
                        if payload.get("sample"):
                            s_seed = _parse_non_bool_int(payload["seed"], "seed", min_val=0, max_val=MAX_SEED) if "seed" in payload else int(state.live_adapter.seed)
                            s_steps = _parse_non_bool_int(payload["steps"], "steps", min_val=1, max_val=500) if "steps" in payload else 40
                            frames = await loop.run_in_executor(None, build_sample_trajectory, s_seed, s_steps)
                            replay_adapter = JsonlReplayAdapter.from_frames(frames, path_label=f"d418_sample_seed_{s_seed}.jsonl")
                        elif isinstance(payload.get("frames"), list):
                            replay_adapter = JsonlReplayAdapter.from_frames(payload["frames"], path_label=label)
                        elif isinstance(payload.get("jsonl_text"), str):
                            replay_adapter = JsonlReplayAdapter.from_jsonl_text(payload["jsonl_text"], path_label=label)
                        elif isinstance(payload.get("path"), str):
                            replay_adapter = JsonlReplayAdapter.from_jsonl_path(resolve_recording_path(payload["path"]))
                        else:
                            raise ValueError("load_replay requires 'path', 'jsonl_text', 'frames', or 'sample': true")
                        async with state.lock:
                            state.active_adapter = replay_adapter
                            state.step_accum = 0.0
                            ack_frame = state.enrich_frame(state.active_adapter.get_observatory_frame())
                    elif cmd == "exit_replay":
                        async with state.lock:
                            state.active_adapter = state.live_adapter
                            state.step_accum = 0.0
                            ack_frame = state.enrich_frame(state.active_adapter.get_observatory_frame())
                    else:
                        if cmd == "reset":
                            prep = getattr(state.active_adapter, "prepare_intervention", None)
                            if callable(prep):
                                await loop.run_in_executor(None, prep, cmd, payload)
                        async with state.lock:
                            if cmd in ("step", "reset"):
                                ack_frame = await loop.run_in_executor(None, state.active_adapter.apply_intervention, cmd, payload)
                            else:
                                ack_frame = state.active_adapter.apply_intervention(cmd, payload)
                            if cmd in ("pause", "reset"):
                                state.step_accum = 0.0
                            if cmd == "step" and state.active_adapter.source_mode == "live":
                                try:
                                    state.recorder.record_frame(ack_frame)
                                except OSError as exc:
                                    _LOGGER.warning("Failed to record frame on WS step: %s", exc)
                            ack_frame = state.enrich_frame(ack_frame)
                except (ValueError, KeyError, TypeError, OverflowError, OSError, RecursionError) as exc:
                    await _send_ws_text(state, ws, json.dumps({"type": "error", "cmd": cmd, "detail": str(exc)}, allow_nan=False))
                    continue

                ack_text = json.dumps({"type": "snapshot", **ack_frame}, separators=(",", ":"), allow_nan=False)
                await _send_ws_text(state, ws, ack_text)
                await _broadcast_text(state, ack_text, skip=ws)
        except WebSocketDisconnect:
            pass
        finally:
            state.clients.discard(ws)
            state.client_locks.pop(ws, None)

    app.mount("/", StaticFiles(directory=str(D414_WEB_DIR), html=True), name="web")
    return app


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Stage 4 Living Amoeba & 3D Brain Observatory Server (d418)")
    parser.add_argument("--host", type=str, default="127.0.0.1")
    parser.add_argument("--port", type=int, default=18418)
    parser.add_argument("--seed", type=int, default=41811)
    parser.add_argument("--fps", type=float, default=12.0)
    parser.add_argument("--replay", type=str, default=None, help="Optional path to .jsonl trajectory file")
    parser.add_argument("--record", type=str, default=None, help="Optional path to record .jsonl trajectory")
    parser.add_argument("--paused", action="store_true", help="Start simulation paused")
    args = parser.parse_args(argv)
    _require(1 <= int(args.port) <= 65535, f"port must be in [1, 65535], got {args.port}")
    _require(0 <= int(args.seed) <= MAX_SEED, f"seed must be in [0, {MAX_SEED}], got {args.seed}")
    _require(math.isfinite(float(args.fps)) and 1.0 <= float(args.fps) <= 60.0, f"fps must be in [1.0, 60.0], got {args.fps}")
    return args


def main(argv: list[str] | None = None) -> int:
    try:
        args = _parse_args(argv)
        app = create_app(
            seed=int(args.seed),
            fps=float(args.fps),
            replay_path=args.replay,
            record_path=args.record,
            start_paused=bool(args.paused),
        )
    except (ValueError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    uvicorn.run(app, host=str(args.host), port=int(args.port), workers=1, log_level="warning")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

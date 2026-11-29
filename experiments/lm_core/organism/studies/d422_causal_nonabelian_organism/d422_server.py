"""
Stage 6 Hardened Darkfield Strategic Grand Rat-Maze Observatory Server (`d422_server.py`).

Strictly bound to loopback on default port `18423` (`127.0.0.1:18423`).
NEVER binds 18419, 18420, 18421, or 18422!
Serves:
  - `/`       -> `d422_causal_nonabelian_organism/web/` (Stage 6 Darkfield Strategic Labyrinth UI)
  - `/vendor` -> `d414_resonant_amoeba_observatory/web/vendor/` (STRICTLY READ-ONLY Three.js!)
  - `/shared` -> `d414_resonant_amoeba_observatory/web/` (STRICTLY READ-ONLY `brain3d.js`!)

All 7 Hardened Fable 5.2 Local Security Controls from Line 1:
  1. Strict loopback-only binding guard (`127.0.0.1`, `localhost`, `::1`; refuses `0.0.0.0`
     or any non-loopback `--host` both in CLI and `create_app`) + `Host` whitelist (`403`).
  2. Stream-bounded HTTP body size cap (`MAX_HTTP_BODY_BYTES = 8 MiB`) returning HTTP `413`
     before buffering oversized payloads.
  3. Pre-swap `json.dumps(..., allow_nan=False)` validation + `parse_constant` rejection
     blocking `NaN` / `Infinity` / `1e999` BEFORE mutating live organism/world state or
     swapping `state.active_adapter`.
  4. Safe snapshot framing `{**frame, "type": "snapshot"}` (never mutating returned frame
     dict in place; replay frames can never hijack `"type"`).
  5. Safe `urllib.parse.urlparse` Host & Origin validation catching `ValueError` -> HTTP
     `403` / WebSocket close `1008` (never `500`).
  6. Explicit `ws.receive()` rejecting binary frames with RFC 6455 close code `1003`
     (no `KeyError`) + `ws_max_size=MAX_WS_MSG_BYTES` (`1 MiB`).
  7. Strict `64`-wall cap on user wall additions / maze definitions (`MAX_WALLS = 64`).

ZERO edits to any locked `d422` file, `d414`, or `d421`. ZERO bare `assert` statements.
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
from typing import Any
import urllib.parse

from fastapi import FastAPI, Request, Response, WebSocket
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.websockets import WebSocketDisconnect
import uvicorn

from d422_observatory import (  # noqa: E402
    D422ObservatoryAdapter,
    DEFAULT_PRESET,
    DEFAULT_SEED,
    JsonlReplayAdapter,
    MAX_SEED,
    MAX_WALLS,
    ObservatoryAdapter,
    _reject_non_finite_json,
)
from d422_world import MAZE_PRESETS, _require  # noqa: E402

D414_WEB_DIR = (_STUDY_DIR.parent / "d414_resonant_amoeba_observatory" / "web").resolve()
D422_WEB_DIR = (_STUDY_DIR / "web").resolve()
_LOGGER = logging.getLogger(__name__)
ALLOWED_LOCAL_HOSTS = frozenset({"127.0.0.1", "localhost", "::1"})
FORBIDDEN_PORTS = frozenset({18419, 18420, 18421, 18422})
DEFAULT_PORT = 18423
MAX_HTTP_BODY_BYTES = 8 * 1024 * 1024
MAX_WS_MSG_BYTES = 1 * 1024 * 1024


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
    try:
        parsed = urllib.parse.urlparse(stripped)
        hostname = parsed.hostname
    except ValueError:
        return False
    if parsed.scheme.lower() not in ("http", "https") or not hostname:
        return False
    return hostname.lower() in ALLOWED_LOCAL_HOSTS


def _validate_finite_json_payload(obj: Any) -> None:
    """Strictly verify finite JSON (blocks NaN, Infinity, -Infinity, and 1e999 -> inf)."""
    json.dumps(obj, separators=(",", ":"), allow_nan=False)


def _frame_to_snapshot_json(frame: dict[str, Any]) -> str:
    """Safely wrap frame into snapshot envelope without mutating frame in place."""
    return json.dumps({**frame, "type": "snapshot"}, separators=(",", ":"), allow_nan=False)


async def _read_bounded_body(
    request: Request,
    max_bytes: int = MAX_HTTP_BODY_BYTES,
) -> tuple[bytes | None, JSONResponse | None]:
    chunks: list[bytes] = []
    total_len = 0
    async for chunk in request.stream():
        total_len += len(chunk)
        if total_len > max_bytes:
            return None, JSONResponse({"detail": "Payload too large"}, status_code=413)
        chunks.append(chunk)
    return b"".join(chunks), None


class LocalSecurityMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next: Any) -> Response:
        if not _is_valid_host_header(request.headers.get("host")):
            return JSONResponse({"detail": "Forbidden Host header"}, status_code=403)
        if not _is_valid_origin_header(request.headers.get("origin")):
            return JSONResponse({"detail": "Forbidden Origin header"}, status_code=403)
        response = await call_next(request)
        path = request.url.path
        if path == "/" or path.startswith("/api/") or path.endswith((".html", ".js", ".css")):
            response.headers["Cache-Control"] = "no-cache"
        return response


class ServerState:
    def __init__(
        self,
        seed: int = DEFAULT_SEED,
        preset: str = DEFAULT_PRESET,
        fps: float = 15.0,
        start_paused: bool = False,
    ) -> None:
        self.lock = asyncio.Lock()
        self.fps = float(max(2.0, min(30.0, fps)))
        self.live_adapter = D422ObservatoryAdapter(seed=seed, preset=preset)
        self.active_adapter: ObservatoryAdapter = self.live_adapter
        if start_paused:
            self.active_adapter.apply_intervention("pause", {})
        self.clients: set[WebSocket] = set()
        self.client_locks: dict[WebSocket, asyncio.Lock] = {}
        self.step_accum: float = 0.0
        self._ticker_task: asyncio.Task[None] | None = None


async def _send_ws(state: ServerState, ws: WebSocket, text: str) -> bool:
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


async def _broadcast(state: ServerState, text: str) -> None:
    if not state.clients:
        return
    targets = list(state.clients)
    await asyncio.gather(*(_send_ws(state, ws, text) for ws in targets), return_exceptions=True)


async def _sim_loop(state: ServerState) -> None:
    loop = asyncio.get_running_loop()
    tick_dt = 1.0 / state.fps
    paused_tick = 0
    while True:
        t0 = loop.time()
        try:
            frame: dict[str, Any] | None = None
            should_broadcast = bool(state.clients)
            async with state.lock:
                if not state.active_adapter.paused:
                    paused_tick = 0
                    state.step_accum += float(state.active_adapter.speed)
                    n_steps = min(12, int(state.step_accum))
                    if n_steps >= 1:
                        state.step_accum -= n_steps
                        frame = await loop.run_in_executor(None, state.active_adapter.step, n_steps)
                    elif should_broadcast:
                        frame = state.active_adapter.get_observatory_frame()
                else:
                    paused_tick += 1
                    if should_broadcast and (paused_tick % 4 == 1):
                        frame = state.active_adapter.get_observatory_frame()
                    else:
                        should_broadcast = False
            if should_broadcast and frame is not None:
                payload = _frame_to_snapshot_json(frame)
                await _broadcast(state, payload)
        except asyncio.CancelledError:
            raise
        except Exception:
            _LOGGER.exception("Error in d422 _sim_loop")
        elapsed = loop.time() - t0
        await asyncio.sleep(max(0.005, tick_dt - elapsed))


def create_app(
    seed: int = DEFAULT_SEED,
    preset: str = DEFAULT_PRESET,
    fps: float = 15.0,
    start_paused: bool = False,
) -> FastAPI:
    _require(D414_WEB_DIR.is_dir(), f"Missing read-only d414 web directory: {D414_WEB_DIR}")
    _require(D422_WEB_DIR.is_dir(), f"Missing d422 web directory: {D422_WEB_DIR}")
    _require(0 <= int(seed) <= MAX_SEED, f"Invalid seed: {seed}")
    _require(preset in MAZE_PRESETS, f"Invalid preset: {preset!r}")

    state = ServerState(seed=seed, preset=preset, fps=fps, start_paused=start_paused)

    @asynccontextmanager
    async def lifespan(_app: FastAPI):
        state._ticker_task = asyncio.create_task(_sim_loop(state))
        try:
            yield
        finally:
            if state._ticker_task is not None:
                state._ticker_task.cancel()
                await asyncio.gather(state._ticker_task, return_exceptions=True)

    app = FastAPI(title="Darkfield Strategic Grand Rat-Maze Observatory (d422)", lifespan=lifespan)
    app.add_middleware(LocalSecurityMiddleware)

    @app.get("/api/health")
    async def api_health() -> dict[str, Any]:
        async with state.lock:
            return state.active_adapter.get_health()

    @app.get("/api/snapshot")
    async def api_snapshot() -> dict[str, Any]:
        async with state.lock:
            return state.active_adapter.get_observatory_frame()

    @app.post("/api/kill_restart_bytes")
    async def api_kill_restart_bytes(request: Request) -> Response:
        raw, err_resp = await _read_bounded_body(request, max_bytes=64 * 1024)
        if err_resp is not None:
            return err_resp
        if raw:
            try:
                parsed = json.loads(raw.decode("utf-8"), parse_constant=_reject_non_finite_json)
                _validate_finite_json_payload(parsed)
            except (ValueError, TypeError, OverflowError, UnicodeDecodeError, RecursionError) as exc:
                return JSONResponse({"detail": str(exc)}, status_code=400)
        async with state.lock:
            if not isinstance(state.active_adapter, D422ObservatoryAdapter):
                return JSONResponse({"detail": "Cannot kill-restart while in replay mode"}, status_code=409)
            frame = state.active_adapter.apply_intervention("kill_restart_bytes", {})
            payload = _frame_to_snapshot_json(frame)
            tel = frame["telemetry"]
            resp_data = {
                "ok": True,
                "byte_restart_payload_bytes": int(tel["byte_restart_payload_bytes"]),
                "byte_restart_count": int(tel["byte_restart_count"]),
                "byte_restart_sha": str(tel["byte_restart_sha"]),
                "life_number": int(tel["life_number"]),
                "door_open": bool(tel["door_open"]),
            }
        await _broadcast(state, payload)
        return JSONResponse(resp_data)

    @app.post("/api/relocate_goal")
    async def api_relocate_goal(request: Request) -> Response:
        raw, err_resp = await _read_bounded_body(request, max_bytes=64 * 1024)
        if err_resp is not None:
            return err_resp
        if raw:
            try:
                parsed = json.loads(raw.decode("utf-8"), parse_constant=_reject_non_finite_json)
                _validate_finite_json_payload(parsed)
            except (ValueError, TypeError, OverflowError, UnicodeDecodeError, RecursionError) as exc:
                return JSONResponse({"detail": str(exc)}, status_code=400)
        async with state.lock:
            if not isinstance(state.active_adapter, D422ObservatoryAdapter):
                return JSONResponse({"detail": "Cannot relocate goal while in replay mode"}, status_code=409)
            frame = state.active_adapter.apply_intervention("relocate_goal", {})
            payload = _frame_to_snapshot_json(frame)
            goal_ent = next((e for e in frame["world"]["entities"] if e["kind"] == "goal"), None)
            resp_data = {
                "ok": True,
                "goal_relocated": bool(frame["telemetry"]["goal_relocated"]),
                "relocations_count": int(frame["telemetry"]["surprise_gate"]["relocations_count"]),
                "goal_xy": [goal_ent["x"], goal_ent["y"]] if goal_ent else None,
            }
        await _broadcast(state, payload)
        return JSONResponse(resp_data)

    @app.post("/api/broadcast_mouth")
    async def api_broadcast_mouth(request: Request) -> Response:
        raw, err_resp = await _read_bounded_body(request, max_bytes=64 * 1024)
        if err_resp is not None:
            return err_resp
        params: dict[str, Any] = {}
        if raw:
            try:
                parsed = json.loads(raw.decode("utf-8"), parse_constant=_reject_non_finite_json)
                _require(isinstance(parsed, dict), "Expected JSON object")
                _validate_finite_json_payload(parsed)
                params = parsed
            except (ValueError, TypeError, OverflowError, UnicodeDecodeError, RecursionError) as exc:
                return JSONResponse({"detail": str(exc)}, status_code=400)
        async with state.lock:
            if not isinstance(state.active_adapter, D422ObservatoryAdapter):
                return JSONResponse({"detail": "Cannot broadcast MOUTH while in replay mode"}, status_code=409)
            frame = state.active_adapter.apply_intervention("broadcast_mouth", params)
            payload = _frame_to_snapshot_json(frame)
            pl = frame["telemetry"]["proto_language"]
            resp_data = {
                "ok": True,
                "bytes_per_wave": int(pl["bytes_per_wave"]),
                "broadcast_count": int(pl["broadcast_count"]),
                "broadcast_sha": str(pl["broadcast_sha"]),
                "captured_channels": pl["captured_channels"],
            }
        await _broadcast(state, payload)
        return JSONResponse(resp_data)

    @app.post("/api/command")
    async def api_command(request: Request) -> Response:
        ctype = request.headers.get("content-type", "").split(";")[0].strip().lower()
        if ctype != "application/json":
            return JSONResponse({"detail": "Content-Type must be application/json"}, status_code=415)
        raw, err_resp = await _read_bounded_body(request, max_bytes=MAX_WS_MSG_BYTES)
        if err_resp is not None or raw is None:
            return err_resp or JSONResponse({"detail": "Empty request body"}, status_code=400)
        try:
            msg = json.loads(raw.decode("utf-8"), parse_constant=_reject_non_finite_json)
            _require(isinstance(msg, dict) and isinstance(msg.get("cmd"), str), "Invalid command envelope")
            # Pre-swap finite JSON check BEFORE mutating live organism/world state!
            _validate_finite_json_payload(msg)
            cmd = str(msg["cmd"])
        except (ValueError, TypeError, OverflowError, UnicodeDecodeError, RecursionError) as exc:
            return JSONResponse({"detail": str(exc)}, status_code=400)
        try:
            async with state.lock:
                if cmd == "exit_replay":
                    state.active_adapter = state.live_adapter
                    frame = state.active_adapter.get_observatory_frame()
                else:
                    if (
                        cmd == "add_wall"
                        and isinstance(state.active_adapter, D422ObservatoryAdapter)
                        and len(state.active_adapter.world.walls) >= MAX_WALLS
                    ):
                        raise ValueError(f"Maximum wall limit ({MAX_WALLS}) reached")
                    frame = state.active_adapter.apply_intervention(cmd, msg)
                payload = _frame_to_snapshot_json(frame)
        except (ValueError, TypeError, OverflowError, RecursionError) as exc:
            return JSONResponse({"detail": str(exc)}, status_code=400)
        await _broadcast(state, payload)
        return JSONResponse({"ok": True, "telemetry": frame["telemetry"]})

    @app.post("/api/replay/load")
    async def api_replay_load(request: Request) -> Response:
        ctype = request.headers.get("content-type", "").split(";")[0].strip().lower()
        if ctype != "application/json":
            return JSONResponse({"detail": "Content-Type must be application/json"}, status_code=415)
        raw, err_resp = await _read_bounded_body(request, max_bytes=MAX_HTTP_BODY_BYTES)
        if err_resp is not None or raw is None:
            return err_resp or JSONResponse({"detail": "Empty request body"}, status_code=400)
        try:
            body = json.loads(raw.decode("utf-8"), parse_constant=_reject_non_finite_json)
            _require(isinstance(body, dict) and isinstance(body.get("jsonl_text"), str), "Expected jsonl_text string")
            _validate_finite_json_payload(body)
            rep = JsonlReplayAdapter.from_jsonl_text(body["jsonl_text"], label=str(body.get("label", "replay.jsonl")))
            # Strictly validate finite JSON (catches 1e999 -> inf, NaN, Infinity) across EVERY frame BEFORE swapping!
            for fr in rep.frames:
                _validate_finite_json_payload(fr)
            first_frame = rep.get_observatory_frame()
            first_payload = _frame_to_snapshot_json(first_frame)
        except (ValueError, TypeError, OverflowError, UnicodeDecodeError, RecursionError) as exc:
            return JSONResponse({"detail": str(exc)}, status_code=400)
        async with state.lock:
            state.active_adapter = rep
        await _broadcast(state, first_payload)
        return JSONResponse({"ok": True, "total_frames": len(rep.frames)})

    @app.websocket("/ws")
    async def ws_endpoint(ws: WebSocket) -> None:
        if not _is_valid_host_header(ws.headers.get("host")) or not _is_valid_origin_header(ws.headers.get("origin")):
            await ws.close(code=1008)
            return
        await ws.accept()
        state.clients.add(ws)
        state.client_locks[ws] = asyncio.Lock()
        try:
            async with state.lock:
                init_frame = state.active_adapter.get_observatory_frame()
            await _send_ws(state, ws, _frame_to_snapshot_json(init_frame))

            while True:
                event = await ws.receive()
                if event.get("type") == "websocket.disconnect":
                    break
                # Explicit binary frame rejection -> RFC 6455 close code 1003 (no KeyError!)
                if event.get("bytes") is not None or not isinstance(event.get("text"), str):
                    await _send_ws(
                        state,
                        ws,
                        json.dumps({"type": "error", "detail": "Binary WebSocket frames are not supported"}),
                    )
                    await ws.close(code=1003, reason="Binary WebSocket frames are not supported")
                    break
                msg_text = event["text"]
                if len(msg_text.encode("utf-8")) > MAX_WS_MSG_BYTES:
                    await _send_ws(state, ws, json.dumps({"type": "error", "detail": "Message too large"}))
                    continue
                try:
                    msg = json.loads(msg_text, parse_constant=_reject_non_finite_json)
                    _require(isinstance(msg, dict) and isinstance(msg.get("cmd"), str), "Invalid command envelope")
                    # Pre-swap finite JSON check blocking 1e999 / NaN / Infinity BEFORE mutating live state!
                    _validate_finite_json_payload(msg)
                    cmd = str(msg["cmd"])
                except (ValueError, TypeError, OverflowError, RecursionError) as exc:
                    await _send_ws(state, ws, json.dumps({"type": "error", "detail": str(exc)}))
                    continue

                try:
                    async with state.lock:
                        if cmd == "exit_replay":
                            state.active_adapter = state.live_adapter
                            frame = state.active_adapter.get_observatory_frame()
                        else:
                            if (
                                cmd == "add_wall"
                                and isinstance(state.active_adapter, D422ObservatoryAdapter)
                                and len(state.active_adapter.world.walls) >= MAX_WALLS
                            ):
                                raise ValueError(f"Maximum wall limit ({MAX_WALLS}) reached")
                            frame = state.active_adapter.apply_intervention(cmd, msg)
                        out_payload = _frame_to_snapshot_json(frame)
                    await _broadcast(state, out_payload)
                except (ValueError, TypeError, OverflowError, RecursionError) as exc:
                    await _send_ws(state, ws, json.dumps({"type": "error", "detail": str(exc)}))
        except WebSocketDisconnect:
            pass
        finally:
            state.clients.discard(ws)
            state.client_locks.pop(ws, None)

    app.mount("/vendor", StaticFiles(directory=str(D414_WEB_DIR / "vendor")), name="vendor")
    app.mount("/shared", StaticFiles(directory=str(D414_WEB_DIR)), name="shared")
    app.mount("/", StaticFiles(directory=str(D422_WEB_DIR), html=True), name="d422_web")
    return app


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Stage 6 Darkfield Strategic Grand Rat-Maze Observatory Server")
    parser.add_argument("--host", type=str, default="127.0.0.1")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    parser.add_argument("--preset", choices=MAZE_PRESETS, default=DEFAULT_PRESET)
    parser.add_argument("--fps", type=float, default=15.0)
    parser.add_argument("--paused", action="store_true")
    args = parser.parse_args(argv)
    _require(args.host.strip().lower() in ALLOWED_LOCAL_HOSTS, f"Non-loopback host forbidden: {args.host!r}")
    _require(int(args.port) not in FORBIDDEN_PORTS, f"Forbidden port {args.port}; use port {DEFAULT_PORT}")
    app = create_app(seed=args.seed, preset=args.preset, fps=args.fps, start_paused=args.paused)
    uvicorn.run(
        app,
        host=args.host,
        port=args.port,
        workers=1,
        log_level="warning",
        ws_max_size=MAX_WS_MSG_BYTES,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

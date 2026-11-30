"""
Stage 8 Clean, Human-Readable Grand Labyrinth Observatory Server (`d428_server.py`).

Strictly bound to loopback on default port `18426` (`127.0.0.1:18426`).
NEVER binds 18419, 18420, 18421, 18422, 18423, 18424, or 18425!
Serves:
  - `/`       -> `d428_grand_labyrinth_gauntlet/web/` (Stage 8 Clean 2-Mode Observatory UI)
  - `/vendor` -> `d414_resonant_amoeba_observatory/web/vendor/` (STRICTLY READ-ONLY Three.js!)
  - `/shared` -> `d414_resonant_amoeba_observatory/web/` (STRICTLY READ-ONLY `brain3d.js`!)

All 7 Hardened Fable Local Security Controls from Line 1:
  1. Strict loopback-only binding guard (`127.0.0.1`, `localhost`, `::1`; refuses `0.0.0.0`
     or any non-loopback `--host`) + forbidden-port guard (`{18419..18425}`) + `Host` whitelist (`403`).
  2. Stream-bounded HTTP body size cap (`MAX_HTTP_BODY_BYTES = 8 MiB`) returning HTTP `413`
     before buffering oversized payloads.
  3. Pre-swap `json.dumps(..., allow_nan=False)` validation + `parse_constant` rejection
     blocking `NaN` / `Infinity` / `1e999` BEFORE mutating live organism/world state.
  4. Safe snapshot framing `{**frame, "type": "snapshot"}` (never mutating returned frame in place).
  5. Safe `urllib.parse.urlparse` Host & Origin validation catching `ValueError` -> HTTP `403` / WS `1008`.
  6. Explicit `ws.receive()` rejecting binary frames with RFC 6455 close code `1003` + `ws_max_size=1 MiB`.
  7. Strict `160`-wall cap (`MAX_WALLS = 160`, properly sized for `10x10` procedural labyrinths).

ZERO edits to any locked `d428` file or `d414`. ZERO bare `assert` statements.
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

from d428_observatory import (  # noqa: E402
    D428ObservatoryAdapter,
    DEFAULT_PRESET,
    DEFAULT_SEED,
    JsonlReplayAdapter,
    MAX_SEED,
    MAX_WALLS,
    ObservatoryAdapter,
    _reject_non_finite_json,
)
from d428_world import MAZE_PRESETS, _require  # noqa: E402

D414_WEB_DIR = (_STUDY_DIR.parent / "d414_resonant_amoeba_observatory" / "web").resolve()
D428_WEB_DIR = (_STUDY_DIR / "web").resolve()
_LOGGER = logging.getLogger(__name__)
ALLOWED_LOCAL_HOSTS = frozenset({"127.0.0.1", "localhost", "::1"})
FORBIDDEN_PORTS = frozenset({18419, 18420, 18421, 18422, 18423, 18424, 18425})
DEFAULT_PORT = 18426
MAX_HTTP_BODY_BYTES = 8 * 1024 * 1024
MAX_WS_MSG_BYTES = 1 * 1024 * 1024


def _extract_host_and_port(host_header: str) -> tuple[str | None, int | None]:
    text = host_header.strip().lower()
    if not text or any(c.isspace() for c in text) or "@" in text or "/" in text:
        return None, None
    if text.startswith("["):
        end = text.find("]")
        if end == -1:
            return None, None
        host = text[1:end]
        rest = text[end + 1 :]
        if not rest:
            return host, None
        if not rest.startswith(":") or not rest[1:].isdigit():
            return None, None
        port_val = int(rest[1:])
        if not (1 <= port_val <= 65535):
            return None, None
        return host, port_val
    if ":" in text:
        host, port_s = text.split(":", 1)
        if not port_s.isdigit():
            return None, None
        port_val = int(port_s)
        if not (1 <= port_val <= 65535):
            return None, None
        return host, port_val
    return text, None


def _is_valid_host_header(host_header: str | None, expected_port: int | None = None) -> bool:
    if not host_header:
        return False
    host, port = _extract_host_and_port(host_header)
    if host not in ALLOWED_LOCAL_HOSTS:
        return False
    if expected_port is not None:
        if port is None:
            return int(expected_port) in (80, 443)
        return int(port) == int(expected_port)
    return True


def _is_valid_origin_header(origin_header: str | None, expected_port: int | None = None) -> bool:
    if origin_header is None:
        return True
    stripped = origin_header.strip()
    if not stripped or stripped.lower() == "null":
        return False
    try:
        parsed = urllib.parse.urlparse(stripped)
        hostname = parsed.hostname
        parsed_port = parsed.port
    except ValueError:
        return False
    scheme = parsed.scheme.lower()
    if scheme not in ("http", "https") or not hostname:
        return False
    if parsed.username is not None or parsed.password is not None:
        return False
    if parsed.path not in ("", "/") or parsed.query or parsed.fragment:
        return False
    if hostname.lower() not in ALLOWED_LOCAL_HOSTS:
        return False
    if expected_port is not None:
        eff_port = int(parsed_port) if parsed_port is not None else (443 if scheme == "https" else 80)
        if eff_port != int(expected_port):
            return False
    return True


def _validate_finite_json_payload(obj: Any) -> None:
    json.dumps(obj, separators=(",", ":"), allow_nan=False)


def _frame_to_snapshot_json(frame: dict[str, Any]) -> str:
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
    def __init__(self, app: Any, expected_port: int | None = None) -> None:
        super().__init__(app)
        self.expected_port = int(expected_port) if expected_port is not None else None

    async def dispatch(self, request: Request, call_next: Any) -> Response:
        if not _is_valid_host_header(request.headers.get("host"), expected_port=self.expected_port):
            resp = JSONResponse({"detail": "Forbidden Host header"}, status_code=403)
        elif not _is_valid_origin_header(request.headers.get("origin"), expected_port=self.expected_port):
            resp = JSONResponse({"detail": "Forbidden Origin header"}, status_code=403)
        else:
            resp = await call_next(request)
            path = request.url.path
            if path == "/" or path.startswith("/api/") or path.endswith((".html", ".js", ".css")):
                resp.headers["Cache-Control"] = "no-cache"
        resp.headers["Content-Security-Policy"] = "frame-ancestors 'none'"
        resp.headers["X-Frame-Options"] = "DENY"
        resp.headers["X-Content-Type-Options"] = "nosniff"
        return resp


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
        self.live_adapter = D428ObservatoryAdapter(seed=seed, preset=preset)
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
                    n_steps = min(8, int(state.step_accum))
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
            _LOGGER.exception("Error in d428 _sim_loop")
        elapsed = loop.time() - t0
        await asyncio.sleep(max(0.005, tick_dt - elapsed))


def create_app(
    seed: int = DEFAULT_SEED,
    preset: str = DEFAULT_PRESET,
    fps: float = 15.0,
    start_paused: bool = False,
    host: str = "127.0.0.1",
    port: int = DEFAULT_PORT,
) -> FastAPI:
    _require(host.strip().lower() in ALLOWED_LOCAL_HOSTS, f"Non-loopback host forbidden: {host!r}")
    _require(int(port) not in FORBIDDEN_PORTS, f"Forbidden port {port}; use port {DEFAULT_PORT}")
    _require(D414_WEB_DIR.is_dir(), f"Missing read-only d414 web directory: {D414_WEB_DIR}")
    _require(D428_WEB_DIR.is_dir(), f"Missing d428 web directory: {D428_WEB_DIR}")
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

    active_port = int(port)
    app = FastAPI(title="Stage 8 Grand Labyrinth Observatory (d428)", lifespan=lifespan)
    app.add_middleware(LocalSecurityMiddleware, expected_port=active_port)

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
        ctype = request.headers.get("content-type", "").split(";")[0].strip().lower()
        if ctype != "application/json":
            return JSONResponse({"detail": "Content-Type must be application/json"}, status_code=415)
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
            if not isinstance(state.active_adapter, D428ObservatoryAdapter):
                return JSONResponse({"detail": "Cannot kill-restart while in replay mode"}, status_code=409)
            frame = state.active_adapter.apply_intervention("kill_restart_bytes", {})
            payload = _frame_to_snapshot_json(frame)
            tel = frame["telemetry"]
            resp_data = {
                "ok": True,
                "byte_restart_payload_bytes": int(tel["byte_restart_payload_bytes"]),
                "byte_restart_count": int(tel["byte_restart_count"]),
                "byte_restart_sha": str(tel["byte_restart_sha"]),
                "roundtrip_err": float(tel["byte_restart_roundtrip_err"]),
                "life_number": int(tel["life_number"]),
                "n_carved": int(tel["n_carved"]),
                "active_floor": int(tel["active_floor"]),
            }
        await _broadcast(state, payload)
        return JSONResponse(resp_data)

    @app.post("/api/relocate_goal")
    async def api_relocate_goal(request: Request) -> Response:
        ctype = request.headers.get("content-type", "").split(";")[0].strip().lower()
        if ctype != "application/json":
            return JSONResponse({"detail": "Content-Type must be application/json"}, status_code=415)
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
            if not isinstance(state.active_adapter, D428ObservatoryAdapter):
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
            if not (isinstance(msg, dict) and isinstance(msg.get("cmd"), str)):
                raise ValueError("Invalid command envelope")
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
                        and isinstance(state.active_adapter, D428ObservatoryAdapter)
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
            if not (isinstance(body, dict) and isinstance(body.get("jsonl_text"), str)):
                raise ValueError("Expected jsonl_text string")
            _validate_finite_json_payload(body)
            rep = JsonlReplayAdapter.from_jsonl_text(body["jsonl_text"], label=str(body.get("label", "replay.jsonl")))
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
        if (
            not _is_valid_host_header(ws.headers.get("host"), expected_port=active_port)
            or not _is_valid_origin_header(ws.headers.get("origin"), expected_port=active_port)
        ):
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
                if event.get("bytes") is not None or not isinstance(event.get("text"), str):
                    await _send_ws(
                        state, ws,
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
                    if not (isinstance(msg, dict) and isinstance(msg.get("cmd"), str)):
                        raise ValueError("Invalid command envelope")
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
                                and isinstance(state.active_adapter, D428ObservatoryAdapter)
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
    app.mount("/", StaticFiles(directory=str(D428_WEB_DIR), html=True), name="d428_web")
    return app


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Stage 8 Clean Grand Labyrinth Observatory Server (d428)")
    parser.add_argument("--host", type=str, default="127.0.0.1")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    parser.add_argument("--preset", choices=MAZE_PRESETS, default=DEFAULT_PRESET)
    parser.add_argument("--fps", type=float, default=15.0)
    parser.add_argument("--paused", action="store_true")
    args = parser.parse_args(argv)
    _require(args.host.strip().lower() in ALLOWED_LOCAL_HOSTS, f"Non-loopback host forbidden: {args.host!r}")
    _require(int(args.port) not in FORBIDDEN_PORTS, f"Forbidden port {args.port}; use port {DEFAULT_PORT}")
    app = create_app(
        seed=args.seed, preset=args.preset, fps=args.fps, start_paused=args.paused,
        host=args.host, port=args.port,
    )
    uvicorn.run(
        app, host=args.host, port=args.port, workers=1, log_level="warning",
        ws_max_size=MAX_WS_MSG_BYTES,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

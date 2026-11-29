"""
End-to-End Observatory Verification Script (`verify_observatory.py`).

1. Generates `artifacts/d419_maze_replay.jsonl` (120 frames) and validates every frame
   read-only against `d414_resonant_amoeba_observatory/observatory_adapter.py`.
2. Launches `d419_server.py` on port `18419`, smoke-tests HTTP & WebSocket commands
   (`set_preset`, `add_wall`, `erase_wall`, `toggle_shortcut`, `set_starvation_mode`).
3. Drives headless Chrome via CDP to render the live WebGL2 Darkfield Particle-Life Maze UI,
   captures screenshots (`artifacts/d419_observatory_ucup.png` and
   `artifacts/d419_observatory_labyrinth.png`), and verifies `0` console & WebGL errors.
4. Writes `artifacts/observatory_verification.json`.

Zero bare `assert` statements.
"""
from __future__ import annotations

import asyncio
import base64
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"

_STUDY_DIR = Path(__file__).resolve().parent
if str(_STUDY_DIR) not in sys.path:
    sys.path.insert(0, str(_STUDY_DIR))

import websockets  # noqa: E402

from d419_maze_world import _require  # noqa: E402
from d419_observatory import generate_maze_replay  # noqa: E402

import socket

def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return int(s.getsockname()[1])


PORT = _free_port()
CDP_PORT = _free_port()


def _http_get_json(url: str) -> dict[str, Any]:
    with urllib.request.urlopen(url, timeout=5.0) as resp:
        _require(resp.status == 200, f"GET {url} returned {resp.status}")
        return json.loads(resp.read().decode("utf-8"))


async def _smoke_test_ws(port: int) -> dict[str, Any]:
    uri = f"ws://127.0.0.1:{port}/ws"
    async with websockets.connect(uri, origin=f"http://127.0.0.1:{port}") as ws:
        init = json.loads(await asyncio.wait_for(ws.recv(), timeout=5.0))
        _require(init.get("type") == "snapshot" and len(init.get("nodes", [])) == 144, "Bad initial WS snapshot")

        async def _send_cmd(payload: dict[str, Any]) -> dict[str, Any]:
            await ws.send(json.dumps(payload))
            for _ in range(8):
                msg = json.loads(await asyncio.wait_for(ws.recv(), timeout=5.0))
                if msg.get("type") == "snapshot":
                    return msg
            raise ValueError(f"No snapshot response for {payload}")

        await _send_cmd({"cmd": "pause"})
        fr_add = await _send_cmd({"cmd": "add_wall", "x1": -0.5, "y1": -0.5, "x2": -0.3, "y2": -0.5})
        n_walls_after_add = len(fr_add["world"]["walls"])
        fr_er = await _send_cmd({"cmd": "erase_wall", "x": -0.4, "y": -0.5, "radius": 0.16})
        n_walls_after_erase = len(fr_er["world"]["walls"])
        _require(n_walls_after_erase < n_walls_after_add, "erase_wall did not remove added wall")

        fr_sc = await _send_cmd({"cmd": "set_preset", "preset": "shortcut_arena"})
        _require(fr_sc["telemetry"]["preset"] == "shortcut_arena", "set_preset failed")
        n_before_gate = len(fr_sc["world"]["walls"])
        fr_open = await _send_cmd({"cmd": "toggle_shortcut"})
        _require(len(fr_open["world"]["walls"]) == n_before_gate - 1, "toggle_shortcut did not open gate")

        fr_st = await _send_cmd({"cmd": "set_starvation_mode", "enabled": False})
        _require(fr_st["telemetry"]["starvation_enabled"] is False, "set_starvation_mode failed")
        await _send_cmd({"cmd": "set_starvation_mode", "enabled": True})
        await _send_cmd({"cmd": "set_preset", "preset": "u_cup"})
        await _send_cmd({"cmd": "pause"})
        # Advance 36 ticks so the amoeba backs out of the U-cup and wraps feelers around the rim!
        fr_u = await _send_cmd({"cmd": "step", "n": 14})
        fr_u = await _send_cmd({"cmd": "step", "n": 12})
        fr_u = await _send_cmd({"cmd": "step", "n": 10})
        return {
            "ws_ok": True,
            "walls_added_and_erased": True,
            "shortcut_toggled": True,
            "ucup_step": int(fr_u["telemetry"]["step"]),
            "ucup_bond_cut_l1": float(fr_u["telemetry"]["bond_cut_l1"]),
        }


async def _cdp_capture_screenshots(port: int, cdp_port: int) -> dict[str, Any]:
    targets = _http_get_json(f"http://127.0.0.1:{cdp_port}/json")
    page_ws_url = None
    for t in targets:
        if t.get("type") == "page" and "webSocketDebuggerUrl" in t:
            page_ws_url = t["webSocketDebuggerUrl"]
            break
    _require(page_ws_url is not None, f"No CDP page target found: {targets}")

    console_errors: list[str] = []
    page_errors: list[str] = []
    webgl_errors: list[str] = []

    async with websockets.connect(page_ws_url, max_size=32 * 1024 * 1024) as cdp:
        msg_id = 0

        async def _call(method: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
            nonlocal msg_id
            msg_id += 1
            cid = msg_id
            await cdp.send(json.dumps({"id": cid, "method": method, "params": params or {}}))
            while True:
                raw = await asyncio.wait_for(cdp.recv(), timeout=15.0)
                ev = json.loads(raw)
                if ev.get("id") == cid:
                    if "error" in ev:
                        raise ValueError(f"CDP {method} error: {ev['error']}")
                    return ev.get("result", {})
                m = ev.get("method", "")
                p = ev.get("params", {})
                if m == "Runtime.consoleAPICalled" and p.get("type") == "error":
                    txt = " ".join(str(a.get("value", a.get("description", ""))) for a in p.get("args", []))
                    console_errors.append(txt)
                elif m == "Runtime.exceptionThrown":
                    page_errors.append(str(p.get("exceptionDetails", {}).get("text", "exception")))
                elif m == "Log.entryAdded" and p.get("entry", {}).get("level") == "error":
                    txt = str(p.get("entry", {}).get("text", ""))
                    if "webgl" in txt.lower():
                        webgl_errors.append(txt)
                    else:
                        console_errors.append(txt)

        await _call("Page.enable")
        await _call("Runtime.enable")
        await _call("Log.enable")
        await _call("Emulation.setDeviceMetricsOverride", {
            "width": 1440, "height": 900, "deviceScaleFactor": 1, "mobile": False,
        })
        await _call("Page.navigate", {"url": f"http://127.0.0.1:{port}/"})
        await asyncio.sleep(2.4)

        # Let WebGL2 particle-life render ~25 animation frames so particles flow cleanly around walls
        diag = await _call("Runtime.evaluate", {
            "expression": """(() => {
                const app = window.__darkfieldMazeApp;
                if (!app) return {ok: false, reason: 'no app'};
                const gl = app.petriView.gl;
                const glErr = gl ? gl.getError() : -1;
                for (let k = 0; k < 20; k++) {
                    app.petriView._stepParticleLife(0.02, app.latestFrame.world);
                }
                app.petriView.render(true);
                app.brain3d.render();
                return {
                    ok: true,
                    glErr,
                    paintCount: app.petriView.paintCount,
                    step: app.latestFrame?.telemetry?.step ?? -1,
                    walls: app.latestFrame?.world?.walls?.length ?? 0,
                    feelers: app.latestFrame?.world?.feelers?.length ?? 0,
                    nodes: app.latestFrame?.nodes?.length ?? 0,
                };
            })()""",
            "returnByValue": True,
        })
        info_u = diag.get("result", {}).get("value", {})
        _require(bool(info_u.get("ok")), f"UI boot check failed: {info_u}")
        if int(info_u.get("glErr", 0)) != 0:
            webgl_errors.append(f"gl.getError()={info_u.get('glErr')}")

        shot1 = await _call("Page.captureScreenshot", {"format": "png"})
        p_ucup = _STUDY_DIR / "artifacts" / "d419_observatory_ucup.png"
        p_ucup.write_bytes(base64.b64decode(shot1["data"]))

        # Switch to Labyrinth, step 36 ticks, and capture second screenshot
        async with websockets.connect(f"ws://127.0.0.1:{port}/ws", origin=f"http://127.0.0.1:{port}") as ws2:
            await asyncio.wait_for(ws2.recv(), timeout=5.0)
            await ws2.send(json.dumps({"cmd": "set_preset", "preset": "labyrinth"}))
            await asyncio.sleep(0.15)
            await ws2.send(json.dumps({"cmd": "pause"}))
            for _ in range(3):
                await ws2.send(json.dumps({"cmd": "step", "n": 14}))
                await asyncio.sleep(0.25)

        await asyncio.sleep(0.8)
        await _call("Runtime.evaluate", {
            "expression": """(() => {
                const app = window.__darkfieldMazeApp;
                for (let k = 0; k < 24; k++) {
                    app.petriView._stepParticleLife(0.02, app.latestFrame.world);
                }
                app.petriView.render(true);
                app.brain3d.render();
                return true;
            })()""",
            "returnByValue": True,
        })
        shot2 = await _call("Page.captureScreenshot", {"format": "png"})
        p_lab = _STUDY_DIR / "artifacts" / "d419_observatory_labyrinth.png"
        p_lab.write_bytes(base64.b64decode(shot2["data"]))

    return {
        "screenshot_path": str(p_ucup),
        "screenshot_labyrinth_path": str(p_lab),
        "ucup_ui_diag": info_u,
        "chrome_console_errors": len(console_errors) + len(page_errors),
        "chrome_webgl_errors": len(webgl_errors),
        "console_error_samples": (console_errors + page_errors)[:5],
        "webgl_error_samples": webgl_errors[:5],
    }


def _find_chrome() -> str:
    for cand in (
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/opt/homebrew/bin/chromium",
    ):
        if Path(cand).is_file():
            return cand
    raise ValueError("No Chrome or Chromium binary found")


def main() -> int:
    replay_info = generate_maze_replay(seed=41911)
    _require(bool(replay_info["d414_schema_valid"]), "Replay failed d414 schema validation")

    srv_cmd = [
        sys.executable,
        str(_STUDY_DIR / "d419_server.py"),
        "--port", str(PORT),
        "--seed", "41911",
        "--preset", "u_cup",
        "--paused",
    ]
    srv = subprocess.Popen(srv_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    chrome_proc = None
    try:
        # Wait for server health
        health = None
        for _ in range(40):
            try:
                health = _http_get_json(f"http://127.0.0.1:{PORT}/api/health")
                if health.get("ok"):
                    break
            except Exception:
                time.sleep(0.25)
        _require(health is not None and bool(health.get("ok")), "d419_server failed to become healthy")
        snap = _http_get_json(f"http://127.0.0.1:{PORT}/api/snapshot")
        _require(len(snap.get("nodes", [])) == 144, "HTTP /api/snapshot node count != 144")

        # Verify Host header hardening rejects evil host (403)
        host_rejected = False
        req_bad = urllib.request.Request(f"http://127.0.0.1:{PORT}/api/health", headers={"Host": "evil.example.com"})
        try:
            urllib.request.urlopen(req_bad, timeout=3.0)
        except urllib.error.HTTPError as e:
            host_rejected = (e.code == 403)
        _require(host_rejected, "Host header guard failed to reject evil.example.com")

        ws_info = asyncio.run(_smoke_test_ws(PORT))

        chrome_bin = _find_chrome()
        user_data_dir = str(_STUDY_DIR / "artifacts" / "_chrome_profile")
        chrome_cmd = [
            chrome_bin,
            "--headless=new",
            "--no-sandbox",
            "--disable-gpu-sandbox",
            "--enable-webgl",
            "--ignore-gpu-blocklist",
            f"--remote-debugging-port={CDP_PORT}",
            f"--user-data-dir={user_data_dir}",
            "about:blank",
        ]
        chrome_proc = subprocess.Popen(chrome_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        for _ in range(30):
            try:
                _http_get_json(f"http://127.0.0.1:{CDP_PORT}/json/version")
                break
            except Exception:
                time.sleep(0.25)
        chrome_info = asyncio.run(_cdp_capture_screenshots(PORT, CDP_PORT))

        out = {
            **replay_info,
            "http_ok": True,
            "host_header_guard_403": host_rejected,
            **ws_info,
            **chrome_info,
        }
        ver_path = _STUDY_DIR / "artifacts" / "observatory_verification.json"
        ver_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(out, indent=2))
        _require(chrome_info["chrome_console_errors"] == 0, f"Chrome console errors: {chrome_info['console_error_samples']}")
        _require(chrome_info["chrome_webgl_errors"] == 0, f"Chrome WebGL errors: {chrome_info['webgl_error_samples']}")
        return 0
    finally:
        if chrome_proc is not None:
            chrome_proc.terminate()
            try:
                chrome_proc.wait(timeout=5)
            except Exception:
                chrome_proc.kill()
        srv.terminate()
        try:
            srv.wait(timeout=5)
        except Exception:
            srv.kill()
        # Clean temporary Chrome profile dir
        import shutil
        prof = _STUDY_DIR / "artifacts" / "_chrome_profile"
        if prof.exists():
            shutil.rmtree(prof, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())

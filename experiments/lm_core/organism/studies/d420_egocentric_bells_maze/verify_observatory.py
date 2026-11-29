"""
End-to-End Stage 5A Observatory Verification Script (`verify_observatory.py`).

1. Generates `artifacts/d420_slam_bells_replay.jsonl` (120 frames) and validates all 120 frames
   read-only against `d414_resonant_amoeba_observatory/observatory_adapter.py`.
2. Launches `d420_server.py` on an OS-assigned ephemeral free port and tests ALL 7 Fable 5.2
   security hardening paths:
     - Stream-bounded `/api/replay/load` (> 8 MiB -> HTTP 413)
     - Non-finite `1e999` rejection -> HTTP 400 without poisoning `active_adapter`
     - Replay payload `"type"` hijack blocked via `{**frame, "type": "snapshot"}`
     - Bad `Host` header -> HTTP 403
     - Malformed `Origin: http://[` -> HTTP 403 and WS close `1008` (never 500)
     - Binary WS frame -> clean JSON error without disconnect/KeyError
     - `add_wall` cap at `64` walls + CLI rejection of non-loopback `--host`
3. Tests live WebSocket commands: `new_trial`, `switch_room`, `new_maze`, `add_wall`/`erase_wall`,
   `set_landmark_slam`, `set_ep_enabled`, `set_bells_ablation`, `set_single_sheet`, `reset`.
4. Drives headless Chrome via CDP at 1440x900 to capture:
     - `artifacts/d420_observatory_foraging.png`
     - `artifacts/d420_observatory_headmap.png`
   Verifies `chrome_console_errors == 0` and `chrome_webgl_errors == 0`, and writes
   `artifacts/observatory_verification.json`.

Zero bare `assert` statements.
"""
from __future__ import annotations

import asyncio
import base64
import http.client
import json
import os
import shutil
import socket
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
from websockets.exceptions import InvalidStatus  # noqa: E402

from d420_observatory import MAX_WALLS, generate_slam_bells_replay  # noqa: E402
from d420_world import _require  # noqa: E402


def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return int(s.getsockname()[1])


def _http_get_json(url: str) -> dict[str, Any]:
    with urllib.request.urlopen(url, timeout=5.0) as resp:
        _require(resp.status == 200, f"GET {url} returned {resp.status}")
        return json.loads(resp.read().decode("utf-8"))


def _http_post_raw(port: int, path: str, body: bytes, headers: dict[str, str] | None = None) -> tuple[int, str]:
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=10.0)
    hdrs = {"Host": f"127.0.0.1:{port}", "Content-Type": "application/json"}
    if headers:
        hdrs.update(headers)
    try:
        conn.request("POST", path, body=body, headers=hdrs)
        resp = conn.getresponse()
        data = resp.read().decode("utf-8", errors="replace")
        return int(resp.status), data
    except (BrokenPipeError, ConnectionResetError):
        # Server may close stream early immediately on 413 response
        resp = conn.getresponse()
        data = resp.read().decode("utf-8", errors="replace")
        return int(resp.status), data
    finally:
        conn.close()


def _http_get_status(port: int, path: str, headers: dict[str, str]) -> int:
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5.0)
    try:
        conn.request("GET", path, headers=headers)
        resp = conn.getresponse()
        resp.read()
        return int(resp.status)
    finally:
        conn.close()


def _test_non_loopback_cli_rejection() -> bool:
    cmd = [
        sys.executable,
        str(_STUDY_DIR / "d420_server.py"),
        "--host", "0.0.0.0",
        "--port", str(_free_port()),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
    return res.returncode != 0 and "Non-loopback host forbidden" in (res.stderr + res.stdout)


async def _test_security_and_ws_commands(port: int, replay_path: Path) -> dict[str, Any]:
    # 1. Bad Host header -> 403
    bad_host_status = _http_get_status(port, "/api/health", {"Host": "evil.example.com"})
    _require(bad_host_status == 403, f"Expected 403 on bad Host, got {bad_host_status}")

    # 2. Malformed Origin (`http://[`) -> HTTP 403 (never 500!)
    bad_origin_http_status = _http_get_status(
        port, "/api/health", {"Host": f"127.0.0.1:{port}", "Origin": "http://["}
    )
    _require(bad_origin_http_status == 403, f"Expected 403 on malformed Origin, got {bad_origin_http_status}")

    # 3. Malformed Origin on WebSocket -> rejected (403 handshake or close 1008, never 500)
    bad_origin_ws_rejected = False
    try:
        async with websockets.connect(
            f"ws://127.0.0.1:{port}/ws",
            additional_headers={"Origin": "http://["},
            open_timeout=5.0,
        ) as ws_bad:
            try:
                await asyncio.wait_for(ws_bad.recv(), timeout=2.0)
            except websockets.exceptions.ConnectionClosed as cc:
                bad_origin_ws_rejected = (cc.code == 1008)
    except InvalidStatus as exc:
        bad_origin_ws_rejected = (exc.response.status_code in (403, 1008))
    except websockets.exceptions.ConnectionClosed as cc:
        bad_origin_ws_rejected = (cc.code == 1008)
    _require(bad_origin_ws_rejected, "Malformed Origin was not rejected on WS endpoint")

    # 4. Stream-bounded /api/replay/load (> 8 MiB -> HTTP 413)
    oversized = b'{"jsonl_text":"' + (b"A" * (8 * 1024 * 1024 + 4096)) + b'"}'
    status_413, _ = _http_post_raw(port, "/api/replay/load", oversized)
    _require(status_413 == 413, f"Expected 413 on >8MiB replay upload, got {status_413}")

    # 5. Non-finite `1e999` rejection -> HTTP 400 WITHOUT poisoning active_adapter
    poison_body = json.dumps({"jsonl_text": '{"nodes":[],"bad":1e999}', "label": "poison.jsonl"}).encode("utf-8")
    status_poison, _ = _http_post_raw(port, "/api/replay/load", poison_body)
    _require(status_poison == 400, f"Expected 400 on 1e999 poison replay, got {status_poison}")
    health_after_poison = _http_get_json(f"http://127.0.0.1:{port}/api/health")
    _require(health_after_poison.get("source_mode") == "live", "1e999 replay poisoned active_adapter!")

    # 6. Replay payload `"type"` override blocked (`{**frame, "type": "snapshot"}`) + full 120-frame replay upload
    first_line = replay_path.read_text(encoding="utf-8").splitlines()[0]
    hijack_obj = json.loads(first_line)
    hijack_obj["type"] = "evil_override"
    hijack_body = json.dumps({"jsonl_text": json.dumps(hijack_obj), "label": "hijack.jsonl"}).encode("utf-8")
    status_hijack, _ = _http_post_raw(port, "/api/replay/load", hijack_body)
    _require(status_hijack == 200, f"Expected 200 for hijack envelope test, got {status_hijack}")

    uri = f"ws://127.0.0.1:{port}/ws"
    async with websockets.connect(uri, origin=f"http://127.0.0.1:{port}") as ws:
        snap_hijack = json.loads(await asyncio.wait_for(ws.recv(), timeout=5.0))
        _require(snap_hijack.get("type") == "snapshot", f"Replay hijacked type: {snap_hijack.get('type')}")

        async def _drain_ws() -> None:
            while True:
                try:
                    await asyncio.wait_for(ws.recv(), timeout=0.05)
                except asyncio.TimeoutError:
                    break

        async def _send_expect_snapshot(
            payload: dict[str, Any],
            pred: Any = None,
        ) -> dict[str, Any]:
            await _drain_ws()
            await ws.send(json.dumps(payload))
            for _ in range(12):
                msg = json.loads(await asyncio.wait_for(ws.recv(), timeout=5.0))
                if msg.get("type") == "error":
                    raise ValueError(f"Unexpected WS error for {payload}: {msg}")
                if msg.get("type") == "snapshot":
                    if pred is None or pred(msg):
                        return msg
            raise ValueError(f"No matching snapshot response for {payload}")

        async def _send_expect_error(payload: dict[str, Any] | bytes) -> dict[str, Any]:
            await _drain_ws()
            if isinstance(payload, bytes):
                await ws.send(payload)
            else:
                await ws.send(json.dumps(payload))
            for _ in range(8):
                msg = json.loads(await asyncio.wait_for(ws.recv(), timeout=5.0))
                if msg.get("type") == "error":
                    return msg
            raise ValueError("Expected WS error message")

        # Return cleanly to live mode
        fr_live = await _send_expect_snapshot(
            {"cmd": "exit_replay"},
            pred=lambda m: m.get("source_mode") == "live",
        )
        _require(fr_live.get("source_mode") == "live" and len(fr_live.get("nodes", [])) == 144, "exit_replay failed")

        # 7. Binary WS frame rejected cleanly without KeyError or disconnect
        bin_err = await _send_expect_error(b"\x00\x01\x02\xffbinary")
        _require("Binary" in str(bin_err.get("detail", "")), f"Unexpected binary error detail: {bin_err}")

        # Verify full 120-frame showcase replay loads cleanly via HTTP POST under 8 MiB
        full_replay_body = json.dumps({
            "jsonl_text": replay_path.read_text(encoding="utf-8"),
            "label": replay_path.name,
        }).encode("utf-8")
        status_full, full_resp_txt = _http_post_raw(port, "/api/replay/load", full_replay_body)
        _require(status_full == 200, f"Full 120-frame replay failed to load: {status_full} {full_resp_txt}")
        _require(json.loads(full_resp_txt).get("total_frames") == 120, "Full replay frame count != 120")
        await _send_expect_snapshot(
            {"cmd": "exit_replay"},
            pred=lambda m: m.get("source_mode") == "live",
        )

        # 8. Live WS command suite: pause, step, add_wall, erase_wall, wall cap 64
        await _send_expect_snapshot({"cmd": "pause"})
        fr_s = await _send_expect_snapshot({"cmd": "step", "n": 10}, pred=lambda m: int(m["telemetry"]["step"]) >= 10)
        _require(int(fr_s["telemetry"]["step"]) >= 10, "step command failed")
        cut_before_trial = float(fr_s["telemetry"]["bond_cut_l1"])

        # new_trial keeps memory & increments life_number
        fr_nt = await _send_expect_snapshot({"cmd": "new_trial"})
        _require(int(fr_nt["telemetry"]["life_number"]) == 2, "new_trial did not increment life_number")
        _require(float(fr_nt["telemetry"]["bond_cut_l1"]) >= cut_before_trial, "new_trial wiped bond memory")

        # add_wall & erase_wall
        n_w0 = len(fr_nt["world"]["walls"])
        fr_aw = await _send_expect_snapshot({"cmd": "add_wall", "x1": -0.45, "y1": 0.10, "x2": -0.25, "y2": 0.10})
        _require(len(fr_aw["world"]["walls"]) == n_w0 + 1, "add_wall did not add wall")
        fr_ew = await _send_expect_snapshot({"cmd": "erase_wall", "x": -0.35, "y": 0.10, "radius": 0.14})
        _require(len(fr_ew["world"]["walls"]) == n_w0, "erase_wall did not remove added wall")

        # Wall cap at 64 walls
        cur_w = len(fr_ew["world"]["walls"])
        for k in range(MAX_WALLS - cur_w):
            x1 = -0.60 + 0.015 * (k % 20)
            y1 = -0.60 + 0.025 * (k // 20)
            fr_cap = await _send_expect_snapshot({"cmd": "add_wall", "x1": x1, "y1": y1, "x2": x1 + 0.10, "y2": y1})
            cur_w = len(fr_cap["world"]["walls"])
        _require(cur_w == MAX_WALLS, f"Expected wall count {MAX_WALLS}, got {cur_w}")
        cap_err = await _send_expect_error({"cmd": "add_wall", "x1": 0.0, "y1": 0.0, "x2": 0.12, "y2": 0.0})
        _require("64" in str(cap_err.get("detail", "")), f"Wall cap error mismatch: {cap_err}")

        # new_maze increments seed and resets wall count cleanly
        seed_before = int(fr_nt["telemetry"]["seed"])
        fr_nm = await _send_expect_snapshot({"cmd": "new_maze"})
        _require(int(fr_nm["telemetry"]["seed"]) == seed_before + 1, "new_maze did not increment seed")
        _require(len(fr_nm["world"]["walls"]) < MAX_WALLS, "new_maze did not build fresh labyrinth")

        # switch_room: Room A -> Room B -> Room A keeping memory
        fr_ra = await _send_expect_snapshot({"cmd": "set_preset", "preset": "two_room_atlas_A"})
        _require(fr_ra["telemetry"]["preset"] == "two_room_atlas_A", "set_preset two_room_atlas_A failed")
        await _send_expect_snapshot({"cmd": "step", "n": 12})
        fr_rb = await _send_expect_snapshot({"cmd": "switch_room"})
        _require(fr_rb["telemetry"]["preset"] == "two_room_atlas_B", "switch_room did not switch A->B")
        _require(int(fr_rb["telemetry"]["life_number"]) == 2, "switch_room did not increment life_number")
        fr_ra2 = await _send_expect_snapshot({"cmd": "switch_room"})
        _require(fr_ra2["telemetry"]["preset"] == "two_room_atlas_A", "switch_room did not switch B->A")

        # Causal ablation toggles: set_landmark_slam, set_ep_enabled, set_bells_ablation, set_single_sheet
        fr_slam_off = await _send_expect_snapshot({"cmd": "set_landmark_slam", "enabled": False})
        _require(fr_slam_off["telemetry"]["interventions"]["landmark_slam"] is False, "set_landmark_slam False failed")
        fr_slam_on = await _send_expect_snapshot({"cmd": "set_landmark_slam", "enabled": True})
        _require(fr_slam_on["telemetry"]["interventions"]["landmark_slam"] is True, "set_landmark_slam True failed")

        fr_ep_off = await _send_expect_snapshot({"cmd": "set_ep_enabled", "enabled": False})
        _require(fr_ep_off["telemetry"]["interventions"]["ep_enabled"] is False, "set_ep_enabled False failed")
        fr_bells_off = await _send_expect_snapshot({"cmd": "set_bells_ablation", "enabled": True})
        _require(fr_bells_off["telemetry"]["interventions"]["bells_ablation"] is True, "set_bells_ablation True failed")
        fr_ss = await _send_expect_snapshot({"cmd": "set_single_sheet", "enabled": True})
        _require(fr_ss["telemetry"]["n_sheets"] == 1, "set_single_sheet True failed")

        # reset wipes back to Life #1 on foraging_labyrinth (seed 42011)
        await _send_expect_snapshot({"cmd": "set_preset", "preset": "foraging_labyrinth"})
        fr_rst = await _send_expect_snapshot({"cmd": "reset", "seed": 42011})
        _require(int(fr_rst["telemetry"]["life_number"]) == 1 and int(fr_rst["telemetry"]["step"]) == 0, "reset failed")

        # Advance foraging_labyrinth through Life 1 -> Life 2 (learned wall scars + EP food valences!)
        for _ in range(9):
            fr_adv = await _send_expect_snapshot({"cmd": "step", "n": 10})
        return {
            "security_hardening": {
                "bad_host_403": True,
                "malformed_origin_http_403": True,
                "malformed_origin_ws_1008": True,
                "oversized_replay_413": True,
                "non_finite_1e999_400_no_poison": True,
                "replay_type_hijack_blocked": True,
                "binary_ws_frame_rejected": True,
                "wall_cap_64_enforced": True,
                "non_loopback_cli_rejected": _test_non_loopback_cli_rejection(),
            },
            "full_120_replay_upload_200": True,
            "ws_commands_verified": [
                "new_trial", "switch_room", "new_maze", "add_wall", "erase_wall",
                "set_landmark_slam", "set_ep_enabled", "set_bells_ablation",
                "set_single_sheet", "reset",
            ],
            "foraging_prep_step": int(fr_adv["telemetry"]["step"]),
            "foraging_prep_life": int(fr_adv["telemetry"]["life_number"]),
            "foraging_prep_goals": int(fr_adv["telemetry"]["goal_captures"]),
            "foraging_prep_valences": fr_adv["telemetry"]["learned_valences"],
            "foraging_prep_scars": int(fr_adv["world"]["subjective_map"]["n_scar_cells"]),
            "foraging_prep_pos_cells": int(fr_adv["world"]["subjective_map"]["n_pos_cells"]),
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

        # Screenshot 1: Pure Biofilm Foraging Labyrinth (Head-Map OFF to showcase maze, soup, landmarks & bells!)
        diag1 = await _call("Runtime.evaluate", {
            "expression": """(() => {
                const app = window.__darkfieldSlamApp;
                if (!app) return {ok: false, reason: 'no app'};
                app.petriView.setHeadMap(false);
                if (app.headBtn) app.headBtn.setAttribute('aria-pressed', 'false');
                if (app.headLegend) app.headLegend.hidden = true;
                for (let k = 0; k < 22; k++) {
                    app.petriView._stepParticleLife(0.02, app.latestFrame.world);
                }
                app.petriView.render(true);
                app.brain3d.render(true);
                const gl = app.petriView.gl;
                const glErr = gl ? gl.getError() : -1;
                const shell = document.querySelector('.shell');
                const petriHdr = document.querySelectorAll('.panel-header')[0];
                const brainHdr = document.querySelectorAll('.panel-header')[1];
                return {
                    ok: true,
                    glErr,
                    paintCount: app.petriView.paintCount,
                    step: app.latestFrame?.telemetry?.step ?? -1,
                    life: app.latestFrame?.telemetry?.life_number ?? -1,
                    walls: app.latestFrame?.world?.walls?.length ?? 0,
                    landmarks: app.latestFrame?.world?.landmarks?.length ?? 0,
                    nodes: app.latestFrame?.nodes?.length ?? 0,
                    scrollOverflowX: document.documentElement.scrollWidth - window.innerWidth,
                    scrollOverflowY: shell ? (shell.scrollHeight - shell.clientHeight) : 0,
                    petriHdrHeight: petriHdr ? Math.round(petriHdr.getBoundingClientRect().height) : 0,
                    brainHdrHeight: brainHdr ? Math.round(brainHdr.getBoundingClientRect().height) : 0,
                };
            })()""",
            "returnByValue": True,
        })
        info_forage = diag1.get("result", {}).get("value", {})
        _require(bool(info_forage.get("ok")), f"UI boot check failed: {info_forage}")
        if int(info_forage.get("glErr", 0)) != 0:
            webgl_errors.append(f"gl.getError()={info_forage.get('glErr')}")

        shot1 = await _call("Page.captureScreenshot", {"format": "png"})
        p_forage = _STUDY_DIR / "artifacts" / "d420_observatory_foraging.png"
        p_forage.write_bytes(base64.b64decode(shot1["data"]))

        # Screenshot 2: "Inside Its Head" 44x44 Subjective Map ON (wall scars + learned food memory + ghost pose!)
        diag2 = await _call("Runtime.evaluate", {
            "expression": """(() => {
                const app = window.__darkfieldSlamApp;
                app.petriView.setHeadMap(true);
                if (app.headBtn) app.headBtn.setAttribute('aria-pressed', 'true');
                if (app.headLegend) app.headLegend.hidden = false;
                for (let k = 0; k < 16; k++) {
                    app.petriView._stepParticleLife(0.02, app.latestFrame.world);
                }
                app.petriView.render(true);
                app.brain3d.render(true);
                const gl = app.petriView.gl;
                return {
                    glErr: gl ? gl.getError() : -1,
                    headMapOn: app.petriView.showHeadMap,
                    smapCells: app.latestFrame?.world?.subjective_map?.cells?.length ?? 0,
                    nScars: app.latestFrame?.world?.subjective_map?.n_scar_cells ?? 0,
                    nPos: app.latestFrame?.world?.subjective_map?.n_pos_cells ?? 0,
                };
            })()""",
            "returnByValue": True,
        })
        info_head = diag2.get("result", {}).get("value", {})
        if int(info_head.get("glErr", 0)) != 0:
            webgl_errors.append(f"gl.getError()={info_head.get('glErr')}")

        shot2 = await _call("Page.captureScreenshot", {"format": "png"})
        p_head = _STUDY_DIR / "artifacts" / "d420_observatory_headmap.png"
        p_head.write_bytes(base64.b64decode(shot2["data"]))

    return {
        "screenshot_foraging_path": str(p_forage),
        "screenshot_headmap_path": str(p_head),
        "foraging_ui_diag": info_forage,
        "headmap_ui_diag": info_head,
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
    port = _free_port()
    cdp_port = _free_port()

    replay_info = generate_slam_bells_replay(seed=42011)
    _require(bool(replay_info["d414_schema_valid"]), "Replay failed d414 schema validation")
    replay_path = Path(replay_info["replay_path"])

    srv_cmd = [
        sys.executable,
        str(_STUDY_DIR / "d420_server.py"),
        "--port", str(port),
        "--seed", "42011",
        "--preset", "foraging_labyrinth",
        "--paused",
    ]
    srv = subprocess.Popen(srv_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    chrome_proc = None
    try:
        health = None
        for _ in range(40):
            try:
                health = _http_get_json(f"http://127.0.0.1:{port}/api/health")
                if health.get("ok"):
                    break
            except Exception:
                time.sleep(0.25)
        _require(health is not None and bool(health.get("ok")), "d420_server failed to become healthy")
        snap = _http_get_json(f"http://127.0.0.1:{port}/api/snapshot")
        _require(len(snap.get("nodes", [])) == 144, "HTTP /api/snapshot node count != 144")

        sec_ws_info = asyncio.run(_test_security_and_ws_commands(port, replay_path))
        _require(
            all(bool(v) for v in sec_ws_info["security_hardening"].values()),
            f"Security hardening failure: {sec_ws_info['security_hardening']}",
        )

        chrome_bin = _find_chrome()
        user_data_dir = str(_STUDY_DIR / "artifacts" / "_chrome_profile")
        chrome_cmd = [
            chrome_bin,
            "--headless=new",
            "--no-sandbox",
            "--disable-gpu-sandbox",
            "--enable-webgl",
            "--ignore-gpu-blocklist",
            f"--remote-debugging-port={cdp_port}",
            f"--user-data-dir={user_data_dir}",
            "about:blank",
        ]
        chrome_proc = subprocess.Popen(chrome_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        for _ in range(30):
            try:
                _http_get_json(f"http://127.0.0.1:{cdp_port}/json/version")
                break
            except Exception:
                time.sleep(0.25)
        chrome_info = asyncio.run(_cdp_capture_screenshots(port, cdp_port))

        out = {
            **replay_info,
            "server_ephemeral_port": int(port),
            "http_ok": True,
            **sec_ws_info,
            **chrome_info,
        }
        ver_path = _STUDY_DIR / "artifacts" / "observatory_verification.json"
        ver_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(out, indent=2))
        _require(
            chrome_info["chrome_console_errors"] == 0,
            f"Chrome console errors: {chrome_info['console_error_samples']}",
        )
        _require(
            chrome_info["chrome_webgl_errors"] == 0,
            f"Chrome WebGL errors: {chrome_info['webgl_error_samples']}",
        )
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
        prof = _STUDY_DIR / "artifacts" / "_chrome_profile"
        if prof.exists():
            shutil.rmtree(prof, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())

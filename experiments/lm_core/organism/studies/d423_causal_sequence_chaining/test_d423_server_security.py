"""
Stage 6B Multi-Story Darkfield Observatory Security, Ablation & Visual Verification Suite
(`test_d423_server_security.py`).

Verifies on strictly loopback `127.0.0.1:18424` (NEVER binds 18419..18423):
  1. All 7 Fable 5.2 security controls:
     - Loopback-only `--host` CLI rejection (`0.0.0.0` forbidden) + forbidden-port guard
       (`18419..18423` rejected!) + bad `Host` header -> HTTP `403`.
     - Stream-bounded HTTP body cap (`> 8 MiB` on `/api/replay/load`) -> HTTP `413`.
     - Pre-swap `allow_nan=False` / `parse_constant` rejection of `NaN`, `Infinity`, `1e999`
       on BOTH `/api/replay/load` AND `/api/command` / WS without mutating live state.
     - Safe snapshot framing `{**frame, "type": "snapshot"}` blocking replay `"type"` hijack.
     - Safe `urlparse` Origin validation catching `ValueError` (`Origin: http://[`) ->
       HTTP `403` and WebSocket close `1008` (never `500`).
     - Explicit `ws.receive()` rejecting binary WebSocket frames with close code `1003`
       (no `KeyError`) + `ws_max_size` (`1009`) enforcement.
     - Strict `64`-wall cap on `add_wall`.
  2. Default `deep3floor_chain_maze` (`SQ2`, 3-Floor Deep Sequential Chain).
  3. All 6 Stage 6B presets (`deep3floor_chain_maze`, `starfish4_causal_hub`,
     `chasm_bridge_relocation`, `serpentine_6x6_corridor`, `long_corridor_2stage`,
     `order_lock_arena`) step cleanly with `0` wall crossings & `0` Lyapunov violations.
  4. Live `R3` Multi-Floor `Kill & Restart (Bytes)` (`POST /api/kill_restart_bytes` & WS),
     `Relocate Goal` (`POST /api/relocate_goal` & WS), `New Trial`, `set_view_floor`,
     live `portal_coupling_mode` (`full` / `none` / `depth1_only` / `decoupled_maxpeak`),
     and live `w_seq_mode` (`directed_partitioned` / `symmetrized` / `terminal_only` / `off`).
  5. `120/120` `d414` replay generation (`artifacts/d423_multifloor_replay.jsonl`, `< 8 MiB`),
     read-only schema check, and live HTTP upload.
  6. `PREREG_LOCK.json` immutability check: exact `10/10 MATCH` across all locked files,
     plus `ast.Assert == 0` across all new Observatory `.py` files!
  7. Optional headless Chrome CDP visual verification (`--capture-preview <png>`):
     `1440x900` screenshot, `0` console errors, `0` page errors, `0` WebGL errors,
     `scrollOverflowX == 0`, `scrollOverflowY == 0`, `rowOverflows == [0, 0, 0]`.

ZERO edits to any locked file. ZERO bare `assert` statements.
"""
from __future__ import annotations

import argparse
import ast
import asyncio
import base64
import hashlib
import http.client
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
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
from websockets.exceptions import ConnectionClosed, InvalidStatus  # noqa: E402

from d423_observatory import (  # noqa: E402
    DEFAULT_PRESET,
    DEFAULT_SEED,
    MAX_WALLS,
    PORTAL_MODES,
    W_SEQ_MODES,
    generate_multifloor_replay,
)
from d423_server import DEFAULT_PORT, FORBIDDEN_PORTS, MAX_HTTP_BODY_BYTES, MAX_WS_MSG_BYTES  # noqa: E402
from d423_world import MAZE_PRESETS, _require  # noqa: E402


def verify_prereg_lock() -> dict[str, Any]:
    """Verify all 10 locked SHA-256 hashes in PREREG_LOCK.json match bit-for-bit."""
    lock_path = _STUDY_DIR / "PREREG_LOCK.json"
    _require(lock_path.is_file(), f"Missing PREREG_LOCK.json: {lock_path}")
    lock = json.loads(lock_path.read_text(encoding="utf-8"))
    expected: dict[str, str] = {}
    expected.update(lock.get("locked_code_sha256", {}))
    expected.update(lock.get("locked_dev_artifacts_sha256", {}))
    _require(len(expected) == 10, f"Expected 10 locked entries, found {len(expected)}")
    matched = 0
    mismatches: list[str] = []
    for rel_path, want_hash in expected.items():
        fp = _STUDY_DIR / rel_path
        if not fp.is_file():
            mismatches.append(f"{rel_path}: MISSING")
            continue
        got_hash = hashlib.sha256(fp.read_bytes()).hexdigest()
        if got_hash == want_hash:
            matched += 1
        else:
            mismatches.append(f"{rel_path}: got {got_hash} != {want_hash}")
    _require(matched == 10 and not mismatches, f"PREREG_LOCK mismatch: {mismatches}")
    return {"matched": matched, "total": len(expected), "all_match": True}


def verify_zero_bare_asserts() -> dict[str, int]:
    """Verify ast.Assert == 0 across all new Stage 6B Observatory Python files."""
    counts: dict[str, int] = {}
    for fname in ("d423_observatory.py", "d423_server.py", "test_d423_server_security.py"):
        fp = _STUDY_DIR / fname
        tree = ast.parse(fp.read_text(encoding="utf-8"), filename=fname)
        n_assert = sum(1 for node in ast.walk(tree) if isinstance(node, ast.Assert))
        _require(n_assert == 0, f"Bare assert found in {fname}: count={n_assert}")
        counts[fname] = n_assert
    return counts


def _http_get_json(url: str) -> dict[str, Any]:
    with urllib.request.urlopen(url, timeout=5.0) as resp:
        _require(resp.status == 200, f"GET {url} returned {resp.status}")
        return json.loads(resp.read().decode("utf-8"))


def _http_post_raw(port: int, path: str, body: bytes, headers: dict[str, str] | None = None) -> tuple[int, str]:
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=12.0)
    hdrs = {"Host": f"127.0.0.1:{port}", "Content-Type": "application/json"}
    if headers:
        hdrs.update(headers)
    try:
        conn.request("POST", path, body=body, headers=hdrs)
        resp = conn.getresponse()
        data = resp.read().decode("utf-8", errors="replace")
        return int(resp.status), data
    except (BrokenPipeError, ConnectionResetError):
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


def _test_non_loopback_cli_rejection(port: int) -> bool:
    cmd = [
        sys.executable,
        str(_STUDY_DIR / "d423_server.py"),
        "--host", "0.0.0.0",
        "--port", str(port),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
    return res.returncode != 0 and "Non-loopback host forbidden" in (res.stderr + res.stdout)


def _test_forbidden_port_cli_rejection() -> bool:
    cmd = [
        sys.executable,
        str(_STUDY_DIR / "d423_server.py"),
        "--host", "127.0.0.1",
        "--port", "18423",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
    return res.returncode != 0 and "Forbidden port" in (res.stderr + res.stdout)


async def _run_security_and_functional_suite(port: int, replay_path: Path) -> dict[str, Any]:
    checks: dict[str, bool] = {}

    # Control 1: Loopback-only CLI guard + forbidden port guard + Bad Host header -> 403
    checks["1_loopback_cli_and_host_403"] = False
    _require(_test_non_loopback_cli_rejection(port), "CLI allowed non-loopback 0.0.0.0 host!")
    _require(_test_forbidden_port_cli_rejection(), "CLI allowed forbidden port 18423!")
    bad_host = _http_get_status(port, "/api/health", {"Host": "evil.example.com"})
    _require(bad_host == 403, f"Expected 403 on bad Host, got {bad_host}")
    checks["1_loopback_cli_and_host_403"] = True

    # Control 2: Stream-bounded HTTP body cap (> 8 MiB -> 413)
    checks["2_streaming_http_413"] = False
    oversized = b'{"jsonl_text":"' + (b"A" * (MAX_HTTP_BODY_BYTES + 4096)) + b'"}'
    st_413, _ = _http_post_raw(port, "/api/replay/load", oversized)
    _require(st_413 == 413, f"Expected 413 on oversized upload, got {st_413}")
    checks["2_streaming_http_413"] = True

    # Control 3: Pre-swap allow_nan=False / parse_constant blocks NaN, Infinity, 1e999 BEFORE mutation!
    checks["3_non_finite_preswap_blocked"] = False
    snap_before = _http_get_json(f"http://127.0.0.1:{port}/api/snapshot")
    _require(
        snap_before["telemetry"]["preset"] == "deep3floor_chain_maze",
        f"Default preset mismatch: {snap_before['telemetry'].get('preset')}",
    )
    for bad_num in ("1e999", "NaN", "Infinity"):
        poison_rep = json.dumps({"jsonl_text": f'{{"nodes":[],"bad":{bad_num}}}', "label": "poison.jsonl"}).encode("utf-8")
        st_p, _ = _http_post_raw(port, "/api/replay/load", poison_rep)
        _require(st_p == 400, f"Expected 400 on {bad_num} replay poison, got {st_p}")
        st_c, _ = _http_post_raw(port, "/api/command", f'{{"cmd":"set_speed","speed":{bad_num}}}'.encode("utf-8"))
        _require(st_c == 400, f"Expected 400 on {bad_num} command poison, got {st_c}")
    health_after = _http_get_json(f"http://127.0.0.1:{port}/api/health")
    _require(health_after.get("source_mode") == "live", "Non-finite poison mutated active_adapter!")
    _require(health_after.get("speed") == snap_before["telemetry"]["speed"], "Non-finite command mutated speed!")
    checks["3_non_finite_preswap_blocked"] = True

    # Control 4: Safe snapshot framing `{**frame, "type": "snapshot"}` blocks replay "type" hijack
    checks["4_safe_snapshot_framing"] = False
    first_line = replay_path.read_text(encoding="utf-8").splitlines()[0]
    hijack_obj = json.loads(first_line)
    hijack_obj["type"] = "evil_override"
    hijack_body = json.dumps({"jsonl_text": json.dumps(hijack_obj), "label": "hijack.jsonl"}).encode("utf-8")
    st_h, _ = _http_post_raw(port, "/api/replay/load", hijack_body)
    _require(st_h == 200, f"Expected 200 for hijack frame load, got {st_h}")

    uri = f"ws://127.0.0.1:{port}/ws"
    async with websockets.connect(uri, origin=f"http://127.0.0.1:{port}") as ws:
        snap_h = json.loads(await asyncio.wait_for(ws.recv(), timeout=5.0))
        _require(snap_h.get("type") == "snapshot", f"Replay hijacked type field: {snap_h.get('type')}")
        raw_snap = _http_get_json(f"http://127.0.0.1:{port}/api/snapshot")
        _require(raw_snap.get("type") != "snapshot", "Returned frame dict mutated in place!")
        await ws.send(json.dumps({"cmd": "exit_replay"}))
        for _ in range(8):
            m = json.loads(await asyncio.wait_for(ws.recv(), timeout=5.0))
            if m.get("type") == "snapshot" and m.get("source_mode") == "live":
                break
    checks["4_safe_snapshot_framing"] = True

    # Control 5: ValueError-safe urlparse Origin validation (`Origin: http://[`) -> HTTP 403 & WS 1008
    checks["5_malformed_origin_403_and_1008"] = False
    st_mo = _http_get_status(port, "/api/health", {"Host": f"127.0.0.1:{port}", "Origin": "http://["})
    _require(st_mo == 403, f"Expected 403 on malformed Origin HTTP, got {st_mo}")
    ws_origin_rejected = False
    try:
        async with websockets.connect(
            uri, additional_headers={"Origin": "http://["}, open_timeout=5.0
        ) as ws_bad:
            try:
                await asyncio.wait_for(ws_bad.recv(), timeout=2.0)
            except ConnectionClosed as cc:
                ws_origin_rejected = (cc.code == 1008)
    except InvalidStatus as exc:
        ws_origin_rejected = (exc.response.status_code in (403, 1008))
    except ConnectionClosed as cc:
        ws_origin_rejected = (cc.code == 1008)
    _require(ws_origin_rejected, "Malformed Origin was not rejected on WS endpoint with 1008/403")
    checks["5_malformed_origin_403_and_1008"] = True

    # Control 6: Explicit ws.receive() rejecting binary frames with close code 1003 + ws_max_size
    checks["6_ws_binary_1003_and_maxsize"] = False
    binary_1003_ok = False
    async with websockets.connect(uri, origin=f"http://127.0.0.1:{port}") as ws_bin:
        _ = await asyncio.wait_for(ws_bin.recv(), timeout=5.0)
        await ws_bin.send(b"\x00\x01\x02\xffbinary")
        try:
            for _ in range(4):
                msg_raw = await asyncio.wait_for(ws_bin.recv(), timeout=3.0)
                if isinstance(msg_raw, str):
                    ev = json.loads(msg_raw)
                    if ev.get("type") == "error" and "Binary" in str(ev.get("detail", "")):
                        continue
        except ConnectionClosed as cc:
            binary_1003_ok = (cc.code == 1003)
    _require(binary_1003_ok, "Binary WS frame did not close cleanly with RFC 6455 code 1003!")

    oversize_ws_ok = False
    try:
        async with websockets.connect(uri, origin=f"http://127.0.0.1:{port}", max_size=4 * 1024 * 1024) as ws_big:
            _ = await asyncio.wait_for(ws_big.recv(), timeout=5.0)
            big_payload = '{"cmd":"pause","pad":"' + ("X" * (MAX_WS_MSG_BYTES + 2048)) + '"}'
            await ws_big.send(big_payload)
            try:
                resp_big = await asyncio.wait_for(ws_big.recv(), timeout=3.0)
                if isinstance(resp_big, str) and "too large" in resp_big.lower():
                    oversize_ws_ok = True
            except ConnectionClosed as cc:
                oversize_ws_ok = (cc.code == 1009)
    except ConnectionClosed as cc:
        oversize_ws_ok = (cc.code == 1009)
    _require(oversize_ws_ok, "Oversized WS message was not rejected by ws_max_size (1009)!")
    checks["6_ws_binary_1003_and_maxsize"] = True

    # Verify full 120-frame d414-validated replay loads cleanly via HTTP POST under 8 MiB
    full_rep_body = json.dumps({
        "jsonl_text": replay_path.read_text(encoding="utf-8"),
        "label": replay_path.name,
    }).encode("utf-8")
    st_full, txt_full = _http_post_raw(port, "/api/replay/load", full_rep_body)
    _require(st_full == 200 and json.loads(txt_full).get("total_frames") == 120, f"120-frame replay upload failed: {st_full}")

    # Live WS functional suite + Control 7 (64-wall cap) + R3 Kill & Restart + Relocate Goal + Live Ablations!
    async with websockets.connect(uri, origin=f"http://127.0.0.1:{port}") as ws:
        _ = await asyncio.wait_for(ws.recv(), timeout=5.0)

        async def _drain() -> None:
            while True:
                try:
                    await asyncio.wait_for(ws.recv(), timeout=0.05)
                except asyncio.TimeoutError:
                    break

        async def _send_snap(payload: dict[str, Any], pred: Any = None) -> dict[str, Any]:
            await _drain()
            await ws.send(json.dumps(payload))
            for _ in range(14):
                m = json.loads(await asyncio.wait_for(ws.recv(), timeout=8.0))
                if m.get("type") == "error":
                    raise ValueError(f"Unexpected WS error for {payload}: {m}")
                if m.get("type") == "snapshot":
                    if pred is None or pred(m):
                        return m
            raise ValueError(f"No matching snapshot for {payload}")

        async def _send_err(payload: dict[str, Any]) -> dict[str, Any]:
            await _drain()
            await ws.send(json.dumps(payload))
            for _ in range(8):
                m = json.loads(await asyncio.wait_for(ws.recv(), timeout=5.0))
                if m.get("type") == "error":
                    return m
            raise ValueError(f"Expected WS error for {payload}")

        fr_live = await _send_snap({"cmd": "exit_replay"}, pred=lambda m: m.get("source_mode") == "live")
        _require(len(fr_live["nodes"]) == 144, "Live frame node count != 144")
        _require(fr_live["telemetry"]["preset"] == "deep3floor_chain_maze", "Default preset != deep3floor_chain_maze")

        # Advance 15 ticks so organism cuts real 56x56 walls & activates Chiral Ring & Coherence Capital
        await _send_snap({"cmd": "pause"})
        fr_adv = await _send_snap({"cmd": "step", "n": 15}, pred=lambda m: int(m["telemetry"]["step"]) >= 15)
        cut_before_kill = float(fr_adv["telemetry"]["bond_cut_l1"])
        scars_before_kill = int(fr_adv["world"]["subjective_map"]["n_scar_cells"])
        _require(cut_before_kill > 0.0 and scars_before_kill > 0, "Organism did not cut 56x56 wall scars!")
        _require(float(fr_adv["telemetry"]["chiral_ring"]["i_chiral"]) > 0.5, "Chiral ring current not active!")
        _require(float(fr_adv["telemetry"]["coherence_capital"]["capital_c"]) > 0.0, "Coherence Capital C == 0!")
        _require(int(fr_adv["telemetry"]["lyapunov_violations"]) == 0, "Lyapunov violation observed!")

        # Test Live Floor View Selector (Auto Active, Floor 0..3)
        for fl_sel in (0, 1, 2, 3, "auto"):
            want_vm = "auto" if fl_sel == "auto" else f"F{fl_sel}"
            fr_vf = await _send_snap(
                {"cmd": "set_view_floor", "floor": fl_sel},
                pred=lambda m, w=want_vm: m["telemetry"]["view_floor_mode"] == w,
            )
            _require(fr_vf["telemetry"]["view_floor_mode"] == want_vm, f"set_view_floor {fl_sel} failed")

        # Test Live portal_coupling_mode switching (all 4 Wave 10 modes!)
        for pm in PORTAL_MODES:
            fr_pm = await _send_snap(
                {"cmd": "set_portal_mode", "mode": pm},
                pred=lambda m, p=pm: m["telemetry"]["interventions"]["portal_coupling_mode"] == p,
            )
            _require(
                fr_pm["telemetry"]["multifloor"]["portal_coupling_mode"] == pm
                and int(fr_pm["telemetry"]["lyapunov_violations"]) == 0,
                f"set_portal_mode {pm} failed",
            )
        await _send_snap({"cmd": "set_portal_mode", "mode": "full"}, pred=lambda m: m["telemetry"]["multifloor"]["portal_coupling_mode"] == "full")

        # Test Live w_seq_mode switching (all 4 Wave 10 modes!)
        for wm in W_SEQ_MODES:
            fr_wm = await _send_snap(
                {"cmd": "set_w_seq_mode", "mode": wm},
                pred=lambda m, w=wm: m["telemetry"]["interventions"]["w_seq_mode"] == w,
            )
            if wm == "symmetrized":
                _require(float(fr_wm["telemetry"]["w_seq"]["asymmetry_ratio"]) == 0.0, "Symmetrized asymmetry != 0.0")
            if wm == "terminal_only":
                _require(float(fr_wm["telemetry"]["w_seq"]["floor0_fro"]) == 0.0, "Terminal-only floor0_fro != 0.0")
        await _send_snap({"cmd": "set_w_seq_mode", "mode": "directed_partitioned"}, pred=lambda m: m["telemetry"]["w_seq"]["mode"] == "directed_partitioned")

        # Test Live R3 Multi-Floor Kill & Restart (Bytes) via HTTP endpoint AND WS command!
        st_kr, txt_kr = _http_post_raw(port, "/api/kill_restart_bytes", b"{}")
        _require(st_kr == 200, f"/api/kill_restart_bytes failed: {st_kr} {txt_kr}")
        kr_resp = json.loads(txt_kr)
        _require(
            kr_resp.get("ok") is True
            and int(kr_resp.get("byte_restart_payload_bytes", 0)) > 1000
            and len(str(kr_resp.get("byte_restart_sha", ""))) == 12
            and int(kr_resp.get("life_number", 0)) == 2,
            f"Unexpected kill_restart_bytes response: {kr_resp}",
        )
        fr_after_kr = _http_get_json(f"http://127.0.0.1:{port}/api/snapshot")
        _require(
            int(fr_after_kr["world"]["subjective_map"]["n_scar_cells"]) == scars_before_kill,
            "R3 Byte Kill-and-Restart lost 56x56 learned wall scars!",
        )

        fr_kr_ws = await _send_snap({"cmd": "kill_restart_bytes"}, pred=lambda m: int(m["telemetry"]["life_number"]) == 3)
        _require(int(fr_kr_ws["telemetry"]["byte_restart_count"]) == 2, "WS kill_restart_bytes failed")

        # Test Live Relocate Goal via HTTP endpoint AND WS command!
        g0 = next(e for e in fr_kr_ws["world"]["entities"] if e["kind"] == "goal")
        st_rg, txt_rg = _http_post_raw(port, "/api/relocate_goal", b"{}")
        _require(st_rg == 200, f"/api/relocate_goal failed: {st_rg} {txt_rg}")
        rg_resp = json.loads(txt_rg)
        _require(rg_resp.get("ok") is True and rg_resp.get("goal_relocated") is True, f"relocate_goal failed: {rg_resp}")
        gx1, gy1 = rg_resp["goal_xy"]
        dist_moved = ((gx1 - g0["x"]) ** 2 + (gy1 - g0["y"]) ** 2) ** 0.5
        _require(dist_moved > 0.40, f"Goal relocation distance too small: {dist_moved}")

        fr_rg_ws = await _send_snap(
            {"cmd": "relocate_goal"},
            pred=lambda m: int(m["telemetry"]["surprise_gate"]["relocations_count"]) == 2,
        )
        _require(int(fr_rg_ws["telemetry"]["surprise_gate"]["relocations_count"]) == 2, "WS relocate_goal count mismatch")

        # Test Place Nutrient, Place Toxin, Flip Entity, New Trial
        n_ent0 = len(fr_rg_ws["world"]["entities"])
        fr_pn = await _send_snap({"cmd": "place_nutrient", "x": 0.10, "y": -0.10}, pred=lambda m: len(m["world"]["entities"]) == n_ent0 + 1)
        nut_id = int(fr_pn["world"]["entities"][-1]["id"])
        fr_fl = await _send_snap({"cmd": "flip_entity", "id": nut_id}, pred=lambda m: any(int(e["id"]) == nut_id and e["kind"] == "toxin" for e in m["world"]["entities"]))
        _require(any(int(e["id"]) == nut_id and e["kind"] == "toxin" for e in fr_fl["world"]["entities"]), "flip_entity failed")
        fr_pt = await _send_snap({"cmd": "place_toxin", "x": -0.10, "y": 0.10}, pred=lambda m: len(m["world"]["entities"]) == n_ent0 + 2)
        _require(len(fr_pt["world"]["entities"]) == n_ent0 + 2, "place_toxin failed")
        fr_nt = await _send_snap({"cmd": "new_trial"}, pred=lambda m: int(m["telemetry"]["life_number"]) == 4)
        _require(int(fr_nt["telemetry"]["life_number"]) == 4, "new_trial failed")

        # Control 7: Strict 64-wall cap on add_wall + erase_wall
        checks["7_wall_cap_64_enforced"] = False
        n_w0 = int(fr_nt["telemetry"]["total_walls"])
        fr_aw = await _send_snap({"cmd": "add_wall", "x1": -0.45, "y1": 0.10, "x2": -0.25, "y2": 0.10}, pred=lambda m: int(m["telemetry"]["total_walls"]) == n_w0 + 1)
        _require(int(fr_aw["telemetry"]["total_walls"]) == n_w0 + 1, "add_wall failed")
        fr_ew = await _send_snap({"cmd": "erase_wall", "x": -0.35, "y": 0.10, "radius": 0.14}, pred=lambda m: int(m["telemetry"]["total_walls"]) == n_w0)
        _require(int(fr_ew["telemetry"]["total_walls"]) == n_w0, "erase_wall failed")

        cur_w = int(fr_ew["telemetry"]["total_walls"])
        for k in range(MAX_WALLS - cur_w):
            x1 = -0.60 + 0.015 * (k % 20)
            y1 = -0.60 + 0.025 * (k // 20)
            want_w = cur_w + 1
            fr_cap = await _send_snap({"cmd": "add_wall", "x1": x1, "y1": y1, "x2": x1 + 0.10, "y2": y1}, pred=lambda m, ww=want_w: int(m["telemetry"]["total_walls"]) == ww)
            cur_w = int(fr_cap["telemetry"]["total_walls"])
        _require(cur_w == MAX_WALLS, f"Expected wall count {MAX_WALLS}, got {cur_w}")
        cap_err = await _send_err({"cmd": "add_wall", "x1": 0.0, "y1": 0.0, "x2": 0.12, "y2": 0.0})
        _require("64" in str(cap_err.get("detail", "")), f"Wall cap error mismatch: {cap_err}")
        checks["7_wall_cap_64_enforced"] = True

        # Test ALL 6 Stage 6B presets step cleanly with 0 wall crossings & 0 Lyapunov violations!
        preset_walls: dict[str, int] = {}
        for p_name in MAZE_PRESETS:
            fr_p = await _send_snap({"cmd": "set_preset", "preset": p_name}, pred=lambda m, pn=p_name: m["telemetry"]["preset"] == pn)
            fr_ps = await _send_snap({"cmd": "step", "n": 10}, pred=lambda m, pn=p_name: m["telemetry"]["preset"] == pn and int(m["telemetry"]["step"]) >= 10)
            _require(int(fr_ps["telemetry"]["wall_crossings"]) == 0, f"Wall crossing on {p_name}")
            _require(int(fr_ps["telemetry"]["lyapunov_violations"]) == 0, f"Lyapunov violation on {p_name}")
            preset_walls[p_name] = int(fr_p["telemetry"]["interior_walls"])
        _require(len(preset_walls) == 6, f"Expected 6 presets tested, got {len(preset_walls)}")

        # Test remaining Stage 6B organ toggles
        for cmd_t, key_t in (
            ("set_surprise_gate", "surprise_gate"),
            ("set_chiral_pacemaker", "chiral_pacemaker"),
            ("set_ep_enabled", "ep_enabled"),
            ("set_landmark_slam", "landmark_slam"),
            ("set_capital_budget", "capital_budget"),
        ):
            f_off = await _send_snap({"cmd": cmd_t, "enabled": False}, pred=lambda m, kt=key_t: m["telemetry"]["interventions"][kt] is False)
            _require(f_off["telemetry"]["interventions"][key_t] is False, f"{cmd_t} False failed")
            f_on = await _send_snap({"cmd": cmd_t, "enabled": True}, pred=lambda m, kt=key_t: m["telemetry"]["interventions"][kt] is True)
            _require(f_on["telemetry"]["interventions"][key_t] is True, f"{cmd_t} True failed")

        # Prep rich live 3-Floor Deep Sequential Chain (`SQ2`) scene for 1440x900 visual preview!
        # Let Life 1 discover Floors 0 -> 1 -> 2, carve staircases & capture Goal, verify live W_seq
        # asymmetry drop on Symmetrized & Floor-0 zeroing on Terminal-Only, then restore clean
        # R3 Byte Restart scene showcasing multi-floor wave warmth pouring down Floor 2 -> 1 -> 0!
        await _send_snap({"cmd": "set_preset", "preset": DEFAULT_PRESET}, pred=lambda m: m["telemetry"]["preset"] == DEFAULT_PRESET)
        await _send_snap({"cmd": "reset", "seed": DEFAULT_SEED}, pred=lambda m: int(m["telemetry"]["step"]) == 0)
        await _send_snap({"cmd": "set_starvation_mode", "enabled": False}, pred=lambda m: m["telemetry"]["starvation_enabled"] is False)
        await _send_snap({"cmd": "set_auto_respawn", "enabled": False}, pred=lambda m: m["telemetry"]["auto_respawn_keep_memory"] is False)
        await _send_snap({"cmd": "pause"}, pred=lambda m: m["telemetry"]["paused"] is True)
        cur_step = 0
        fr_vis = fr_live
        for _ in range(42):
            cur_step += 16
            fr_vis = await _send_snap({"cmd": "step", "n": 16}, pred=lambda m, s=cur_step: int(m["telemetry"]["step"]) >= s)
            if int(fr_vis["telemetry"]["goal_captures"]) >= 1 and int(fr_vis["telemetry"]["n_carved"]) >= 3:
                break
        _require(int(fr_vis["telemetry"]["n_carved"]) >= 3, f"Expected >= 3 carved floors, got {fr_vis['telemetry']['n_carved']}")
        _require(float(fr_vis["telemetry"]["w_seq"]["asymmetry_ratio"]) > 0.5, "Expected directed W_seq asymmetry > 0.5 after Goal capture")

        # Verify live portal ablation drops Floor 0 wave flux when Myopic, and restores on Full!
        await _send_snap({"cmd": "set_starvation_mode", "enabled": True}, pred=lambda m: m["telemetry"]["starvation_enabled"] is True)
        await _send_snap({"cmd": "set_auto_respawn", "enabled": True}, pred=lambda m: m["telemetry"]["auto_respawn_keep_memory"] is True)
        await _send_snap({"cmd": "kill_restart_bytes"}, pred=lambda m: int(m["telemetry"]["byte_restart_count"]) >= 1)
        cur_step_after = int(_http_get_json(f"http://127.0.0.1:{port}/api/snapshot")["telemetry"]["step"])
        for k in range(1, 5):
            fr_vis = await _send_snap({"cmd": "step", "n": 12}, pred=lambda m, s=cur_step_after + k * 12: int(m["telemetry"]["step"]) >= s)
        fr_myo = await _send_snap({"cmd": "set_portal_mode", "mode": "none"}, pred=lambda m: m["telemetry"]["multifloor"]["portal_coupling_mode"] == "none")
        _require(float(fr_myo["telemetry"]["multifloor"]["portal_flux_in"]) == 0.0, "Myopic portal_flux_in != 0.0")
        fr_vis = await _send_snap({"cmd": "set_portal_mode", "mode": "full"}, pred=lambda m: m["telemetry"]["multifloor"]["portal_coupling_mode"] == "full")
        _require(float(fr_vis["telemetry"]["multifloor"]["portal_flux_in"]) > 0.0, "Coupled Full portal_flux_in <= 0.0")

    return {
        "security_controls": checks,
        "security_passed_count": sum(1 for v in checks.values() if v),
        "security_total_count": len(checks),
        "preset_interior_walls": preset_walls,
        "r3_byte_restart_endpoint_ok": True,
        "r3_byte_restart_payload_bytes": int(kr_resp["byte_restart_payload_bytes"]),
        "r3_byte_restart_sha": str(kr_resp["byte_restart_sha"]),
        "relocate_goal_endpoint_ok": True,
        "relocate_goal_dist": round(float(dist_moved), 4),
        "full_120_replay_upload_200": True,
        "preview_scene_step": int(fr_vis["telemetry"]["step"]),
        "preview_scene_life": int(fr_vis["telemetry"]["life_number"]),
        "preview_scene_n_carved": int(fr_vis["telemetry"]["n_carved"]),
        "preview_scene_portals": int(fr_vis["telemetry"]["multifloor"]["n_distinct_portals"]),
        "preview_scene_portal_flux": float(fr_vis["telemetry"]["multifloor"]["portal_flux_in"]),
        "preview_scene_capital_c": float(fr_vis["telemetry"]["coherence_capital"]["capital_c"]),
        "preview_scene_walls": int(fr_vis["telemetry"]["interior_walls"]),
        "preview_scene_scars": int(fr_vis["world"]["subjective_map"]["n_scar_cells"]),
        "preview_scene_bytes": int(fr_vis["telemetry"]["byte_restart_payload_bytes"]),
    }


def _find_chrome() -> str:
    for cand in (
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/opt/homebrew/bin/chromium",
    ):
        if Path(cand).is_file():
            return cand
    raise ValueError("No Chrome or Chromium binary found")


async def _cdp_capture_preview(port: int, cdp_port: int, out_png: Path) -> dict[str, Any]:
    targets = _http_get_json(f"http://127.0.0.1:{cdp_port}/json")
    page_ws_url = next((t["webSocketDebuggerUrl"] for t in targets if t.get("type") == "page" and "webSocketDebuggerUrl" in t), None)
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

        diag = await _call("Runtime.evaluate", {
            "expression": """(() => {
                const app = window.__darkfieldMultiStoryApp;
                if (!app) return {ok: false, reason: 'no app'};
                app.petriView.setHeadMap(true);
                for (let k = 0; k < 20; k++) {
                    app.petriView._stepParticleLife(0.02, app.latestFrame.world);
                }
                app.petriView.render(true);
                app.brain3d.render(true);
                const gl = app.petriView.gl;
                const glErr = gl ? gl.getError() : -1;
                const shell = document.querySelector('.shell');
                const topBar = document.querySelector('.top-bar');
                const dock = document.querySelector('.bottom-dock');
                const rows = Array.from(document.querySelectorAll('.top-row-main, .top-row-controls, .falsifier-deck, .floor-view-bar'));
                const rowOverflows = rows.map((el) => Math.max(0, Math.round(el.scrollWidth - el.clientWidth)));
                return {
                    ok: true,
                    glErr,
                    paintCount: app.petriView.paintCount,
                    step: app.latestFrame?.telemetry?.step ?? -1,
                    life: app.latestFrame?.telemetry?.life_number ?? -1,
                    preset: app.latestFrame?.telemetry?.preset ?? '?',
                    nCarved: app.latestFrame?.telemetry?.n_carved ?? 0,
                    portals: app.latestFrame?.telemetry?.multifloor?.n_distinct_portals ?? 0,
                    capitalC: app.latestFrame?.telemetry?.coherence_capital?.capital_c ?? 0,
                    walls: app.latestFrame?.world?.walls?.length ?? 0,
                    interiorWalls: app.latestFrame?.telemetry?.interior_walls ?? 0,
                    nodes: app.latestFrame?.nodes?.length ?? 0,
                    scars: app.latestFrame?.world?.subjective_map?.n_scar_cells ?? 0,
                    bytePayload: app.latestFrame?.telemetry?.byte_restart_payload_bytes ?? 0,
                    scrollOverflowX: Math.round(document.documentElement.scrollWidth - window.innerWidth),
                    scrollOverflowY: shell ? Math.round(shell.scrollHeight - shell.clientHeight) : 0,
                    topBarHeight: topBar ? Math.round(topBar.getBoundingClientRect().height) : 0,
                    dockHeight: dock ? Math.round(dock.getBoundingClientRect().height) : 0,
                    rowOverflows,
                };
            })()""",
            "returnByValue": True,
        })
        info = diag.get("result", {}).get("value", {})
        _require(bool(info.get("ok")), f"UI boot check failed: {info}")
        if int(info.get("glErr", 0)) != 0:
            webgl_errors.append(f"gl.getError()={info.get('glErr')}")

        shot = await _call("Page.captureScreenshot", {"format": "png"})
        out_png.parent.mkdir(parents=True, exist_ok=True)
        out_png.write_bytes(base64.b64decode(shot["data"]))

    return {
        "preview_png_path": str(out_png),
        "ui_diag": info,
        "chrome_console_errors": len(console_errors),
        "chrome_page_errors": len(page_errors),
        "chrome_webgl_errors": len(webgl_errors),
        "console_error_samples": console_errors[:5],
        "page_error_samples": page_errors[:5],
        "webgl_error_samples": webgl_errors[:5],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify Stage 6B d423 Observatory Security, Replay & UI")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    parser.add_argument("--cdp-port", type=int, default=19424)
    parser.add_argument("--capture-preview", type=str, default=None)
    args = parser.parse_args(argv)
    _require(args.port not in FORBIDDEN_PORTS, f"Forbidden port: {args.port}")

    # 0. Verify PREREG_LOCK.json 10/10 MATCH & zero bare asserts before running!
    lock_before = verify_prereg_lock()
    ast_asserts = verify_zero_bare_asserts()

    # 1. Generate & validate 120/120 d414 replay frames
    replay_info = generate_multifloor_replay(seed=DEFAULT_SEED)
    _require(bool(replay_info["d414_schema_valid"]) and replay_info["n_frames"] == 120, "120/120 d414 replay failed")
    replay_path = Path(replay_info["replay_path"])

    # 2. Launch d423_server.py strictly on 127.0.0.1:18424
    srv_cmd = [
        sys.executable,
        str(_STUDY_DIR / "d423_server.py"),
        "--host", "127.0.0.1",
        "--port", str(args.port),
        "--seed", str(DEFAULT_SEED),
        "--preset", DEFAULT_PRESET,
        "--paused",
    ]
    srv = subprocess.Popen(srv_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    chrome_proc = None
    prof_dir = Path(tempfile.mkdtemp(prefix="d423_cdp_", dir="/tmp"))
    try:
        health = None
        for _ in range(48):
            try:
                health = _http_get_json(f"http://127.0.0.1:{args.port}/api/health")
                if health.get("ok"):
                    break
            except Exception:
                time.sleep(0.25)
        _require(health is not None and bool(health.get("ok")), f"d423_server failed to become healthy on 127.0.0.1:{args.port}")

        sec_info = asyncio.run(_run_security_and_functional_suite(args.port, replay_path))
        _require(
            sec_info["security_passed_count"] == sec_info["security_total_count"] == 7,
            f"Security controls failed: {sec_info['security_controls']}",
        )

        chrome_info: dict[str, Any] | None = None
        if args.capture_preview:
            chrome_bin = _find_chrome()
            chrome_cmd = [
                chrome_bin,
                "--headless=new",
                "--no-sandbox",
                "--disable-gpu-sandbox",
                "--enable-webgl",
                "--ignore-gpu-blocklist",
                f"--remote-debugging-port={args.cdp_port}",
                f"--user-data-dir={prof_dir}",
                "about:blank",
            ]
            chrome_proc = subprocess.Popen(chrome_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            cdp_ready = False
            for _ in range(40):
                try:
                    _http_get_json(f"http://127.0.0.1:{args.cdp_port}/json/version")
                    cdp_ready = True
                    break
                except Exception:
                    time.sleep(0.25)
            _require(cdp_ready, f"Headless Chrome CDP did not become ready on port {args.cdp_port}")
            chrome_info = asyncio.run(_cdp_capture_preview(args.port, args.cdp_port, Path(args.capture_preview)))
            _require(chrome_info["chrome_console_errors"] == 0, f"Console errors: {chrome_info['console_error_samples']}")
            _require(chrome_info["chrome_page_errors"] == 0, f"Page errors: {chrome_info['page_error_samples']}")
            _require(chrome_info["chrome_webgl_errors"] == 0, f"WebGL errors: {chrome_info['webgl_error_samples']}")
            ui = chrome_info["ui_diag"]
            _require(int(ui["scrollOverflowX"]) == 0, f"Horizontal overflow detected: {ui}")
            _require(int(ui["scrollOverflowY"]) == 0, f"Vertical overflow detected: {ui}")
            _require(all(int(v) == 0 for v in ui["rowOverflows"]), f"Row overflow detected: {ui}")

        lock_after = verify_prereg_lock()
        out = {
            "port": int(args.port),
            "prereg_lock_before": lock_before,
            "prereg_lock_after": lock_after,
            "zero_bare_asserts": ast_asserts,
            "replay": replay_info,
            **sec_info,
            "browser_visual_check": chrome_info,
        }
        print(json.dumps(out, indent=2))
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
        if prof_dir.exists():
            shutil.rmtree(prof_dir, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())

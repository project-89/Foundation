"""
Stage 8 Clean Grand Labyrinth Observatory Security, Replay & Headless Chrome Visual
Verification Suite (`test_d428_server_security.py`).

Verifies strictly on loopback `127.0.0.1:18426` (NEVER binds 18419..18425):
  1. All 7 Hardened Fable Server Security Controls:
     - Loopback-only `--host` CLI rejection (`0.0.0.0` forbidden) + forbidden-port guard
       (`18419..18425` rejected) + bad `Host` header -> HTTP `403`.
     - Stream-bounded HTTP body cap (`> 8 MiB` on `/api/replay/load`) -> HTTP `413`.
     - Pre-swap `allow_nan=False` / `parse_constant` rejection of `NaN`, `Infinity`, `1e999`
       on BOTH `/api/replay/load` AND `/api/command` without mutating live state.
     - Safe snapshot framing `{**frame, "type": "snapshot"}` blocking replay `"type"` hijack.
     - Safe `urlparse` Origin validation catching `ValueError` (`Origin: http://[`) ->
       HTTP `403` and WebSocket close `1008` (never `500`).
     - Explicit `ws.receive()` rejecting binary WebSocket frames with close code `1003`
       + `ws_max_size` (`1009`) enforcement.
     - Strict `160`-wall cap (`MAX_WALLS = 160`, properly sized for `10x10` procedural labyrinths)
       on `add_wall` + `erase_wall`.
  2. All 6 Stage 8 procedural labyrinth presets (`rat_labyrinth_8x8` ~48 walls,
     `grand_gauntlet_10x10` 78 interior walls, `causal_quest_8x8`, `tolman_rewiring_8x8`,
     `full_stack_survival_8x8`, `branching_deadend_8x8`) step cleanly with `0` wall crossings,
     `0` Lyapunov violations, `sm_logdet_err < 1e-10`, plus `New Maze` wall-signature diff proof!
  3. All single-factor ablation controls (`Habit Pool`, `grad I_t Novelty`, `Chiral Omega`,
     `SLAM 52D`, `Resonator alpha`, `Portals`, `EP Capital Pool`), interactive tools
     (`Move Goal`, `Draw Wall`, `Erase Wall`, `Drop Toxin`, `Drop Food`), `Relocate Goal`,
     and `Kill & Restart (Bytes)` (`0.0` exact round-trip error).
  4. `120/120` `d414` replay generation (`artifacts/d428_stage8_replay.jsonl`, `< 8 MiB`),
     read-only schema validation, and live HTTP upload.
  5. `PREREG_LOCK.json` immutability (`12/12 ALL MATCH` before & after) + `ast.Assert == 0`
     + pure-physics AST check across ALL `.py` files in `d428_grand_labyrinth_gauntlet/`.
  6. Optional headless Chrome CDP `1440x900` visual & functional verification
     (`--capture-preview <clean.png> --capture-inspector <inspector.png>`):
     - Default Clean Lab mode: `Physics Inspector` collapsed by default, maze canvas `>= 58%`
       viewport width, plain-English narrator non-empty, `scrollOverflowX == 0`,
       `scrollOverflowY == 0`, `0` console/page/WebGL errors (`glErr == 0`).
     - Interactive UI verification: clicking `New Maze` changes wall geometry, cycling all 5+
       presets, toggling `Physics Inspector` OPEN (`0` overflow, `0` errors) and CLOSED again.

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

from d428_observatory import (  # noqa: E402
    BANK_POOL_MODES,
    CHIRAL_OMEGA_MODES,
    D428ObservatoryAdapter,
    DEFAULT_PRESET,
    DEFAULT_SEED,
    MAX_WALLS,
    NOVELTY_MODES,
    OBSERVATORY_PRESETS,
    PORTAL_MODES,
    RESONATOR_MODES,
    SLAM_MODES,
    W_SEQ_POOL_MODES,
    generate_stage8_replay,
)
from d428_server import DEFAULT_PORT, FORBIDDEN_PORTS, MAX_HTTP_BODY_BYTES, MAX_WS_MSG_BYTES  # noqa: E402
from d428_world import _require  # noqa: E402

FORBIDDEN_IMPORTS = frozenset({"torch", "jax", "tensorflow", "sklearn", "pickle", "dill", "cloudpickle"})


def verify_prereg_lock() -> dict[str, Any]:
    """Verify all 12 locked SHA-256 hashes in PREREG_LOCK.json match bit-for-bit."""
    lock_path = _STUDY_DIR / "PREREG_LOCK.json"
    _require(lock_path.is_file(), f"Missing PREREG_LOCK.json: {lock_path}")
    lock = json.loads(lock_path.read_text(encoding="utf-8"))
    expected: dict[str, str] = {}
    expected.update(lock.get("locked_code_sha256", {}))
    expected.update(lock.get("locked_dev_artifacts_sha256", {}))
    _require(len(expected) == 12, f"Expected 12 locked entries, found {len(expected)}")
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
    _require(matched == 12 and not mismatches, f"PREREG_LOCK mismatch: {mismatches}")
    return {"matched": matched, "total": len(expected), "all_match": True}


def verify_ast_hygiene() -> dict[str, Any]:
    """Verify ast.Assert == 0 and ZERO forbidden AI/ML/pickle imports across ALL .py files."""
    assert_counts: dict[str, int] = {}
    bad_imports: list[str] = []
    for fp in sorted(_STUDY_DIR.rglob("*.py")):
        tree = ast.parse(fp.read_text(encoding="utf-8"), filename=fp.name)
        n_assert = sum(1 for node in ast.walk(tree) if isinstance(node, ast.Assert))
        _require(n_assert == 0, f"Bare assert found in {fp}: count={n_assert}")
        assert_counts[str(fp.relative_to(_STUDY_DIR))] = n_assert
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    root_mod = alias.name.split(".")[0]
                    if root_mod in FORBIDDEN_IMPORTS:
                        bad_imports.append(f"{fp.name}:{alias.name}")
            elif isinstance(node, ast.ImportFrom) and node.module:
                root_mod = node.module.split(".")[0]
                if root_mod in FORBIDDEN_IMPORTS:
                    bad_imports.append(f"{fp.name}:{node.module}")
    _require(not bad_imports, f"Forbidden AI/ML/pickle imports detected: {bad_imports}")
    return {"zero_bare_asserts": assert_counts, "forbidden_imports": 0, "all_clean": True}


def _http_get_json(url: str) -> dict[str, Any]:
    with urllib.request.urlopen(url, timeout=6.0) as resp:
        _require(resp.status == 200, f"GET {url} returned {resp.status}")
        return json.loads(resp.read().decode("utf-8"))


def _http_post_raw(port: int, path: str, body: bytes, headers: dict[str, str] | None = None) -> tuple[int, str]:
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=14.0)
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


def _http_post_custom(port: int, path: str, body: bytes, headers: dict[str, str]) -> tuple[int, str]:
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=14.0)
    try:
        conn.request("POST", path, body=body, headers=headers)
        resp = conn.getresponse()
        data = resp.read().decode("utf-8", errors="replace")
        return int(resp.status), data
    except (BrokenPipeError, ConnectionResetError):
        resp = conn.getresponse()
        data = resp.read().decode("utf-8", errors="replace")
        return int(resp.status), data
    finally:
        conn.close()


def _http_get_status_and_headers(port: int, path: str, headers: dict[str, str]) -> tuple[int, dict[str, str]]:
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=6.0)
    try:
        conn.request("GET", path, headers=headers)
        resp = conn.getresponse()
        resp.read()
        hdr_map = {k.lower(): v for k, v in resp.getheaders()}
        return int(resp.status), hdr_map
    finally:
        conn.close()


def _http_get_status(port: int, path: str, headers: dict[str, str]) -> int:
    status, _ = _http_get_status_and_headers(port, path, headers)
    return status


def _test_non_loopback_cli_rejection(port: int) -> bool:
    cmd = [sys.executable, str(_STUDY_DIR / "d428_server.py"), "--host", "0.0.0.0", "--port", str(port)]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=12)
    return res.returncode != 0 and "Non-loopback host forbidden" in (res.stderr + res.stdout)


def _test_forbidden_port_cli_rejection() -> list[int]:
    rejected: list[int] = []
    for fport in sorted(FORBIDDEN_PORTS):
        cmd = [sys.executable, str(_STUDY_DIR / "d428_server.py"), "--host", "127.0.0.1", "--port", str(fport)]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=12)
        if not (res.returncode != 0 and "Forbidden port" in (res.stderr + res.stdout)):
            raise ValueError(f"CLI allowed forbidden port {fport}!")
        rejected.append(int(fport))
    _require(len(rejected) == 7 and set(rejected) == set(range(18419, 18426)), f"Expected all 7 forbidden ports tested, got {rejected}")
    return rejected


def _verify_web_js_zero_xss_sinks() -> dict[str, Any]:
    web_dir = _STUDY_DIR / "web"
    sinks = ("innerHTML", "outerHTML", "insertAdjacentHTML", "document.write")
    hits: list[str] = []
    files_checked: list[str] = []
    for fp in sorted(web_dir.glob("*.js")):
        files_checked.append(fp.name)
        text = fp.read_text(encoding="utf-8")
        for lineno, line in enumerate(text.splitlines(), 1):
            for s in sinks:
                if s in line:
                    hits.append(f"{fp.name}:{lineno}:{s}")
    _require(not hits, f"XSS sink(s) detected in web/*.js: {hits}")
    return {"files_checked": files_checked, "xss_sink_hits": 0, "clean": True}


def _verify_step0_snapshot_no_premature_c0() -> dict[str, Any]:
    adapter = D428ObservatoryAdapter(seed=DEFAULT_SEED, preset=DEFAULT_PRESET)
    _require(adapter.org.step_count == 0 and not adapter.org._thermo_c0_initialized, "Fresh org should have uninitialized C_0")
    _ = adapter.get_observatory_frame()
    _require(
        adapter.org.step_count == 0 and not adapter.org._thermo_c0_initialized,
        "Step-0 get_observatory_frame() prematurely locked _thermo_c0_initialized!",
    )
    _ = adapter.step(1)
    _require(
        adapter.org.step_count == 1 and bool(adapter.org._thermo_c0_initialized),
        "Tick-1 step(1) did not initialize C_0!",
    )
    return {
        "step0_c0_uninitialized": True,
        "tick1_c0_initialized": True,
        "tick1_c0_nats": round(float(adapter.org.initial_coherence_capital_nats), 6),
    }


async def _run_security_and_functional_suite(port: int, replay_path: Path) -> dict[str, Any]:
    checks: dict[str, bool] = {}

    # Control 1: Loopback-only CLI guard + ALL 7 forbidden ports (18419..18425) + Bad/Cross-Port Host -> 403
    checks["1_loopback_cli_7ports_and_host_403"] = False
    _require(_test_non_loopback_cli_rejection(port), "CLI allowed non-loopback 0.0.0.0 host!")
    forbidden_ports_tested = _test_forbidden_port_cli_rejection()
    bad_host = _http_get_status(port, "/api/health", {"Host": "evil.example.com"})
    _require(bad_host == 403, f"Expected 403 on bad Host, got {bad_host}")
    cross_port_host = _http_get_status(port, "/api/health", {"Host": "127.0.0.1:9999"})
    _require(cross_port_host == 403, f"Expected 403 on cross-port Host 127.0.0.1:9999, got {cross_port_host}")
    checks["1_loopback_cli_7ports_and_host_403"] = True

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
        snap_before["telemetry"]["preset"] == DEFAULT_PRESET,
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

    # Control 5: Malformed Origin (`http://[`) AND Cross-Port Origin (`http://127.0.0.1:9999`) -> HTTP 403 & WS 403/1008
    checks["5_origin_malformed_and_crossport_403"] = False
    for bad_origin in ("http://[", "http://127.0.0.1:9999", "http://localhost:9999", "http://127.0.0.1", "null"):
        st_mo = _http_get_status(port, "/api/health", {"Host": f"127.0.0.1:{port}", "Origin": bad_origin})
        _require(st_mo == 403, f"Expected 403 on Origin={bad_origin!r} HTTP, got {st_mo}")
        ws_origin_rejected = False
        try:
            async with websockets.connect(uri, additional_headers={"Origin": bad_origin}, open_timeout=5.0) as ws_bad:
                try:
                    await asyncio.wait_for(ws_bad.recv(), timeout=2.0)
                except ConnectionClosed as cc:
                    ws_origin_rejected = (cc.code == 1008)
        except InvalidStatus as exc:
            ws_origin_rejected = (exc.response.status_code in (403, 1008))
        except ConnectionClosed as cc:
            ws_origin_rejected = (cc.code == 1008)
        _require(ws_origin_rejected, f"Origin={bad_origin!r} was not rejected on WS endpoint with HTTP 403 / WS 1008")
    checks["5_origin_malformed_and_crossport_403"] = True

    # Control 6: Explicit ws.receive() rejecting binary frames with close code 1003 + ws_max_size (1009)
    checks["6_ws_binary_1003_and_maxsize"] = False
    binary_1003_ok = False
    async with websockets.connect(uri, origin=f"http://127.0.0.1:{port}") as ws_bin:
        _ = await asyncio.wait_for(ws_bin.recv(), timeout=5.0)
        await ws_bin.send(b"\x00\x01\x02\xffbinary")
        try:
            for _ in range(16):
                msg_raw = await asyncio.wait_for(ws_bin.recv(), timeout=3.0)
                if isinstance(msg_raw, str):
                    _ = json.loads(msg_raw)
        except ConnectionClosed as cc:
            binary_1003_ok = (cc.code == 1003)
    _require(binary_1003_ok, "Binary WS frame did not close cleanly with RFC 6455 code 1003!")

    # Control 8: Strict Content-Type: application/json required on ALL state-mutating POST endpoints (415)
    checks["8_content_type_json_415_all_posts"] = False
    for post_ep in ("/api/kill_restart_bytes", "/api/relocate_goal", "/api/command", "/api/replay/load"):
        st_missing, _ = _http_post_custom(port, post_ep, b"{}", {"Host": f"127.0.0.1:{port}"})
        _require(st_missing == 415, f"Expected 415 on {post_ep} without Content-Type, got {st_missing}")
        st_plain, _ = _http_post_custom(
            port, post_ep, b"{}", {"Host": f"127.0.0.1:{port}", "Content-Type": "text/plain"},
        )
        _require(st_plain == 415, f"Expected 415 on {post_ep} with text/plain, got {st_plain}")
    checks["8_content_type_json_415_all_posts"] = True

    # Control 9: Clickjacking CSP frame-ancestors 'none' + X-Frame-Options: DENY + zero web/*.js XSS sinks
    checks["9_csp_frame_ancestors_xfo_and_zero_xss"] = False
    for hdr_ep in ("/", "/api/health"):
        st_hdr, resp_hdrs = _http_get_status_and_headers(port, hdr_ep, {"Host": f"127.0.0.1:{port}"})
        _require(st_hdr == 200, f"Expected 200 on {hdr_ep}, got {st_hdr}")
        csp_val = resp_hdrs.get("content-security-policy", "")
        xfo_val = resp_hdrs.get("x-frame-options", "")
        xcto_val = resp_hdrs.get("x-content-type-options", "")
        _require("frame-ancestors 'none'" in csp_val, f"Missing frame-ancestors 'none' on {hdr_ep}: {csp_val!r}")
        _require(xfo_val.upper() == "DENY", f"Missing X-Frame-Options: DENY on {hdr_ep}: {xfo_val!r}")
        _require(xcto_val.lower() == "nosniff", f"Missing X-Content-Type-Options: nosniff on {hdr_ep}: {xcto_val!r}")
    xss_audit = _verify_web_js_zero_xss_sinks()
    checks["9_csp_frame_ancestors_xfo_and_zero_xss"] = True

    # Control 10: Step-0 /api/snapshot does NOT prematurely lock C_0 = 0.0 before Tick 1
    checks["10_step0_snapshot_preserves_c0"] = False
    c0_audit = _verify_step0_snapshot_no_premature_c0()
    checks["10_step0_snapshot_preserves_c0"] = True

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

    # Live WS functional suite + Control 7 (160-wall cap) + ALL Stage 8 ablations + New Maze + R3 Bytes + Relocate Goal!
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
            for _ in range(16):
                m = json.loads(await asyncio.wait_for(ws.recv(), timeout=10.0))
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
        _require(fr_live["telemetry"]["preset"] == DEFAULT_PRESET, f"Default preset != {DEFAULT_PRESET}")
        _require(bool(fr_live["telemetry"]["narrator"]["headline"]), "Empty live narrator headline")

        await _send_snap({"cmd": "pause"})
        fr_adv = await _send_snap({"cmd": "step", "n": 12}, pred=lambda m: int(m["telemetry"]["step"]) >= 12)
        scars_before_kill = int(fr_adv["world"]["subjective_map"]["n_scar_cells"])
        _require(scars_before_kill > 0, "Organism did not cut 88x88 wall scars!")
        _require(float(fr_adv["telemetry"]["directional_novelty"]["sm_logdet_err"]) < 1e-10, "SM logdet error >= 1e-10!")
        _require(float(fr_adv["telemetry"]["coherence_capital"]["thermo_margin_nats"]) >= 0.0, "Thermo ledger margin < 0!")
        _require(int(fr_adv["telemetry"]["lyapunov_violations"]) == 0, "Lyapunov violation observed!")

        # Test ALL single-factor ablation controls
        ablation_tests = [
            ("set_w_seq_pool_mode", "w_seq_capital_mode", W_SEQ_POOL_MODES, "shared_pool"),
            ("set_novelty_mode", "novelty_mode", NOVELTY_MODES, "directional_sm"),
            ("set_chiral_omega", "chiral_omega_mode", CHIRAL_OMEGA_MODES, "+0.55"),
            ("set_slam_mode", "slam_mode", SLAM_MODES, "on"),
            ("set_resonator_mode", "resonator_mode", RESONATOR_MODES, "phase_lock_018"),
            ("set_portal_mode", "portal_coupling_mode", PORTAL_MODES, "full"),
            ("set_bank_pool_mode", "ep_budget_mode", BANK_POOL_MODES, "shared_pool"),
        ]
        for cmd_name, iv_key, modes, restore_val in ablation_tests:
            for mv in modes:
                await _send_snap(
                    {"cmd": cmd_name, "mode": mv},
                    pred=lambda m, k=iv_key, v=mv: m["telemetry"]["interventions"][k] == v,
                )
            await _send_snap(
                {"cmd": cmd_name, "mode": restore_val},
                pred=lambda m, k=iv_key, v=restore_val: m["telemetry"]["interventions"][k] == v,
            )

        # Test Live R3 Kill & Restart (Bytes) via HTTP + WS (`0.0` exact round-trip!)
        st_kr, txt_kr = _http_post_raw(port, "/api/kill_restart_bytes", b"{}")
        _require(st_kr == 200, f"/api/kill_restart_bytes failed: {st_kr} {txt_kr}")
        kr_resp = json.loads(txt_kr)
        _require(
            kr_resp.get("ok") is True
            and int(kr_resp.get("byte_restart_payload_bytes", 0)) > 1000
            and float(kr_resp.get("roundtrip_err", 1.0)) == 0.0
            and int(kr_resp.get("life_number", 0)) == 2,
            f"Unexpected kill_restart_bytes response: {kr_resp}",
        )
        fr_after_kr = _http_get_json(f"http://127.0.0.1:{port}/api/snapshot")
        _require(
            int(fr_after_kr["world"]["subjective_map"]["n_scar_cells"]) == scars_before_kill,
            "R3 Byte Kill-and-Restart lost 88x88 learned wall scars!",
        )

        # Test Live Relocate Goal via HTTP + interactive tools (`Move Goal`, `Drop Food`, `Drop Toxin`)
        st_rg, txt_rg = _http_post_raw(port, "/api/relocate_goal", b"{}")
        _require(st_rg == 200, f"/api/relocate_goal failed: {st_rg} {txt_rg}")
        rg_resp = json.loads(txt_rg)
        _require(rg_resp.get("ok") is True and rg_resp.get("goal_relocated") is True, f"relocate_goal failed: {rg_resp}")

        await _send_snap({"cmd": "move_goal", "x": 0.25, "y": -0.25})
        n_ent0 = len(_http_get_json(f"http://127.0.0.1:{port}/api/snapshot")["world"]["entities"])
        await _send_snap({"cmd": "place_nutrient", "x": 0.10, "y": -0.10}, pred=lambda m: len(m["world"]["entities"]) == n_ent0 + 1)
        await _send_snap({"cmd": "place_toxin", "x": -0.10, "y": 0.10}, pred=lambda m: len(m["world"]["entities"]) == n_ent0 + 2)

        # Test New Maze changes wall geometry & seed
        sig0 = str(_http_get_json(f"http://127.0.0.1:{port}/api/health")["wall_signature"])
        seed0 = int(_http_get_json(f"http://127.0.0.1:{port}/api/health")["seed"])
        fr_nm = await _send_snap({"cmd": "new_maze"}, pred=lambda m, s0=seed0: int(m["telemetry"]["seed"]) != s0)
        sig1 = str(fr_nm["telemetry"]["wall_signature"])
        _require(sig1 != sig0, f"New Maze produced identical wall signature: {sig0} == {sig1}")

        # Control 7: Strict 160-wall cap on add_wall + erase_wall (tested on 10x10 Grand Gauntlet!)
        checks["7_wall_cap_160_enforced"] = False
        fr_10 = await _send_snap({"cmd": "set_preset", "preset": "grand_gauntlet_10x10"}, pred=lambda m: m["telemetry"]["preset"] == "grand_gauntlet_10x10")
        n_w0 = int(fr_10["telemetry"]["total_walls"])
        _require(int(fr_10["telemetry"]["interior_walls"]) == 78, f"Expected 78 interior walls on 10x10, got {fr_10['telemetry']['interior_walls']}")
        await _send_snap({"cmd": "add_wall", "x1": -0.45, "y1": 0.10, "x2": -0.25, "y2": 0.10}, pred=lambda m: int(m["telemetry"]["total_walls"]) == n_w0 + 1)
        fr_ew = await _send_snap({"cmd": "erase_wall", "x": -0.35, "y": 0.10, "radius": 0.14}, pred=lambda m: int(m["telemetry"]["total_walls"]) == n_w0)
        cur_w = int(fr_ew["telemetry"]["total_walls"])
        for k in range(MAX_WALLS - cur_w):
            x1 = -0.80 + 0.02 * (k % 30)
            y1 = -0.80 + 0.04 * (k // 30)
            want_w = cur_w + 1
            fr_cap = await _send_snap(
                {"cmd": "add_wall", "x1": x1, "y1": y1, "x2": x1 + 0.10, "y2": y1},
                pred=lambda m, ww=want_w: int(m["telemetry"]["total_walls"]) == ww,
            )
            cur_w = int(fr_cap["telemetry"]["total_walls"])
        _require(cur_w == MAX_WALLS, f"Expected wall count {MAX_WALLS}, got {cur_w}")
        cap_err = await _send_err({"cmd": "add_wall", "x1": 0.0, "y1": 0.0, "x2": 0.12, "y2": 0.0})
        _require(str(MAX_WALLS) in str(cap_err.get("detail", "")), f"Wall cap error mismatch: {cap_err}")
        checks["7_wall_cap_160_enforced"] = True

        # Test ALL 6 Stage 8 procedural presets step cleanly with 0 wall crossings, 0 Lyap violations, SM err < 1e-10!
        preset_walls: dict[str, int] = {}
        for p_name in OBSERVATORY_PRESETS:
            fr_p = await _send_snap({"cmd": "set_preset", "preset": p_name}, pred=lambda m, pn=p_name: m["telemetry"]["preset"] == pn)
            fr_ps = await _send_snap({"cmd": "step", "n": 10}, pred=lambda m, pn=p_name: m["telemetry"]["preset"] == pn and int(m["telemetry"]["step"]) >= 10)
            _require(int(fr_ps["telemetry"]["wall_crossings"]) == 0, f"Wall crossing on {p_name}")
            _require(int(fr_ps["telemetry"]["lyapunov_violations"]) == 0, f"Lyapunov violation on {p_name}")
            _require(float(fr_ps["telemetry"]["directional_novelty"]["sm_logdet_err"]) < 1e-10, f"SM err >= 1e-10 on {p_name}")
            preset_walls[p_name] = int(fr_p["telemetry"]["interior_walls"])
        _require(len(preset_walls) == 6, f"Expected 6 presets tested, got {len(preset_walls)}")

        # Prep rich live Stage 8 scene on default `rat_labyrinth_8x8` (~100 steps with visible trail & narrator!)
        await _send_snap({"cmd": "set_preset", "preset": DEFAULT_PRESET}, pred=lambda m: m["telemetry"]["preset"] == DEFAULT_PRESET)
        await _send_snap({"cmd": "reset", "seed": DEFAULT_SEED}, pred=lambda m: int(m["telemetry"]["step"]) == 0)
        await _send_snap({"cmd": "set_starvation_mode", "enabled": True}, pred=lambda m: m["telemetry"]["starvation_enabled"] is True)
        await _send_snap({"cmd": "pause"}, pred=lambda m: m["telemetry"]["paused"] is True)
        cur_step = 0
        fr_vis = fr_live
        for _ in range(7):
            cur_step += 16
            fr_vis = await _send_snap({"cmd": "step", "n": 16}, pred=lambda m, s=cur_step: int(m["telemetry"]["step"]) >= s)

    return {
        "security_controls": checks,
        "security_passed_count": sum(1 for v in checks.values() if v),
        "security_total_count": len(checks),
        "forbidden_ports_tested": forbidden_ports_tested,
        "web_js_xss_audit": xss_audit,
        "step0_c0_audit": c0_audit,
        "preset_interior_walls": preset_walls,
        "new_maze_wall_diff": {"before": sig0, "after": sig1, "changed": sig0 != sig1},
        "r3_byte_restart_endpoint_ok": True,
        "r3_byte_restart_payload_bytes": int(kr_resp["byte_restart_payload_bytes"]),
        "r3_byte_restart_sha": str(kr_resp["byte_restart_sha"]),
        "r3_byte_restart_roundtrip_err": float(kr_resp["roundtrip_err"]),
        "relocate_goal_endpoint_ok": True,
        "full_120_replay_upload_200": True,
        "preview_scene_step": int(fr_vis["telemetry"]["step"]),
        "preview_scene_trail_len": len(fr_vis["world"]["trail"]),
        "preview_scene_narrator": str(fr_vis["telemetry"]["narrator"]["headline"]),
        "preview_scene_scars": int(fr_vis["world"]["subjective_map"]["n_scar_cells"]),
    }


def _find_chrome() -> str:
    for cand in (
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/opt/homebrew/bin/chromium",
    ):
        if Path(cand).is_file():
            return cand
    raise ValueError("No Chrome or Chromium binary found")


async def _cdp_verify_and_capture(
    port: int,
    cdp_port: int,
    out_clean_png: Path,
    out_inspector_png: Path | None,
) -> dict[str, Any]:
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

        async def _eval(js: str) -> Any:
            res = await _call("Runtime.evaluate", {"expression": js, "returnByValue": True, "awaitPromise": True})
            if "exceptionDetails" in res:
                raise ValueError(f"JS eval exception: {res['exceptionDetails']}")
            return res.get("result", {}).get("value")

        await _call("Page.enable")
        await _call("Runtime.enable")
        await _call("Log.enable")
        await _call("Emulation.setDeviceMetricsOverride", {
            "width": 1440, "height": 900, "deviceScaleFactor": 1, "mobile": False,
        })
        await _call("Page.navigate", {"url": f"http://127.0.0.1:{port}/"})
        await asyncio.sleep(2.2)

        # 1. Verify default Clean Lab mode
        clean_diag = await _eval("""(() => {
            const app = window.__d428ObservatoryApp;
            if (!app || !app.latestFrame) return {ok: false, reason: 'app or frame missing'};
            app.petriView.render(true);
            app.brain3d.render(true);
            const gl = app.petriView.gl;
            const glErr = gl ? gl.getError() : -1;
            const drawer = document.getElementById('physics-inspector');
            const toggleBtn = document.getElementById('btn-inspector-toggle');
            const canvasEl = document.getElementById('petri-canvas');
            const narratorEl = document.getElementById('narrator-headline');
            const sidebarCards = document.querySelectorAll('.sidebar-col > .lab-card');
            const cRect = canvasEl ? canvasEl.getBoundingClientRect() : {width: 0, height: 0};
            const shell = document.querySelector('.lab-shell');
            const topBar = document.querySelector('.top-bar');
            return {
                ok: true,
                glErr,
                paintCount: app.petriView.paintCount,
                inspectorCollapsed: Boolean(drawer && (drawer.hidden || getComputedStyle(drawer).display === 'none')),
                inspectorAriaExpanded: toggleBtn ? toggleBtn.getAttribute('aria-expanded') : null,
                sidebarCardCount: sidebarCards.length,
                canvasWidth: Math.round(cRect.width),
                canvasHeight: Math.round(cRect.height),
                canvasWidthRatio: Number((cRect.width / window.innerWidth).toFixed(4)),
                narratorText: narratorEl ? narratorEl.textContent.trim() : '',
                preset: app.latestFrame.telemetry?.preset || '',
                interiorWalls: app.latestFrame.telemetry?.interior_walls || 0,
                seed: app.latestFrame.telemetry?.seed || 0,
                wallSig: app.latestFrame.telemetry?.wall_signature || '',
                step: app.latestFrame.telemetry?.step || 0,
                trailLen: (app.latestFrame.world?.trail || []).length,
                nodes: (app.latestFrame.nodes || []).length,
                scrollOverflowX: Math.max(0, Math.round(document.documentElement.scrollWidth - window.innerWidth)),
                scrollOverflowY: Math.max(0, Math.round((shell ? shell.scrollHeight - shell.clientHeight : 0))),
                topBarOverflowX: topBar ? Math.max(0, Math.round(topBar.scrollWidth - topBar.clientWidth)) : 0,
            };
        })()""")
        _require(bool(clean_diag and clean_diag.get("ok")), f"Clean Lab UI boot failed: {clean_diag}")
        _require(bool(clean_diag["inspectorCollapsed"]), f"Physics Inspector not collapsed by default: {clean_diag}")
        _require(float(clean_diag["canvasWidthRatio"]) >= 0.58, f"Maze canvas width ratio < 58%: {clean_diag}")
        _require(len(str(clean_diag["narratorText"])) >= 12, f"Narrator text empty/short: {clean_diag}")
        _require(int(clean_diag["sidebarCardCount"]) == 3, f"Expected exactly 3 sidebar cards, got {clean_diag['sidebarCardCount']}")
        _require(int(clean_diag["scrollOverflowX"]) == 0, f"Horizontal overflow in Clean Lab: {clean_diag}")
        _require(int(clean_diag["scrollOverflowY"]) == 0, f"Vertical overflow in Clean Lab: {clean_diag}")
        _require(int(clean_diag["topBarOverflowX"]) == 0, f"Top bar overflow in Clean Lab: {clean_diag}")
        if int(clean_diag.get("glErr", 0)) != 0:
            webgl_errors.append(f"Clean Lab gl.getError()={clean_diag.get('glErr')}")

        # Capture Clean Lab screenshot
        shot_clean = await _call("Page.captureScreenshot", {"format": "png"})
        out_clean_png.parent.mkdir(parents=True, exist_ok=True)
        out_clean_png.write_bytes(base64.b64decode(shot_clean["data"]))

        # 2. Toggle Physics Inspector OPEN -> verify 0 overflow & 0 errors -> capture secondary screenshot -> close!
        insp_diag = await _eval("""(async () => {
            const btn = document.getElementById('btn-inspector-toggle');
            const drawer = document.getElementById('physics-inspector');
            btn.click();
            await new Promise((r) => setTimeout(r, 250));
            const app = window.__d428ObservatoryApp;
            app.petriView.render(true);
            const dRect = drawer.getBoundingClientRect();
            const shell = document.querySelector('.lab-shell');
            return {
                open: !drawer.hidden && getComputedStyle(drawer).display !== 'none',
                ariaExpanded: btn.getAttribute('aria-expanded'),
                drawerWidth: Math.round(dRect.width),
                drawerHeight: Math.round(dRect.height),
                scrollOverflowX: Math.max(0, Math.round(document.documentElement.scrollWidth - window.innerWidth)),
                scrollOverflowY: Math.max(0, Math.round((shell ? shell.scrollHeight - shell.clientHeight : 0))),
                glErr: app.petriView.gl ? app.petriView.gl.getError() : -1,
            };
        })()""")
        _require(bool(insp_diag and insp_diag.get("open")), f"Physics Inspector failed to open: {insp_diag}")
        _require(int(insp_diag["scrollOverflowX"]) == 0 and int(insp_diag["scrollOverflowY"]) == 0, f"Inspector overflow: {insp_diag}")
        if int(insp_diag.get("glErr", 0)) != 0:
            webgl_errors.append(f"Inspector gl.getError()={insp_diag.get('glErr')}")

        if out_inspector_png is not None:
            shot_insp = await _call("Page.captureScreenshot", {"format": "png"})
            out_inspector_png.parent.mkdir(parents=True, exist_ok=True)
            out_inspector_png.write_bytes(base64.b64decode(shot_insp["data"]))

        closed_again = await _eval("""(async () => {
            document.getElementById('btn-inspector-toggle').click();
            await new Promise((r) => setTimeout(r, 150));
            const drawer = document.getElementById('physics-inspector');
            return Boolean(drawer.hidden || getComputedStyle(drawer).display === 'none');
        })()""")
        _require(bool(closed_again), "Physics Inspector failed to close again")

        # 3. Click "New Maze" in the live UI -> verify wall signature & seed actually change!
        nm_ui = await _eval("""(async () => {
            const app = window.__d428ObservatoryApp;
            const beforeSig = app.latestFrame.telemetry.wall_signature;
            const beforeSeed = app.latestFrame.telemetry.seed;
            document.getElementById('btn-new-maze').click();
            for (let k = 0; k < 25; k++) {
                await new Promise((r) => setTimeout(r, 120));
                if (app.latestFrame.telemetry.seed !== beforeSeed) break;
            }
            return {
                beforeSeed,
                afterSeed: app.latestFrame.telemetry.seed,
                beforeSig,
                afterSig: app.latestFrame.telemetry.wall_signature,
                changed: app.latestFrame.telemetry.wall_signature !== beforeSig,
            };
        })()""")
        _require(bool(nm_ui and nm_ui.get("changed")), f"UI New Maze did not change wall geometry: {nm_ui}")

        # 4. Cycle through the 5 core procedural presets via the UI dropdown -> verify wall counts & 0 errors!
        preset_ui = await _eval("""(async () => {
            const app = window.__d428ObservatoryApp;
            const sel = document.getElementById('preset-select');
            const targets = [
                'rat_labyrinth_8x8',
                'grand_gauntlet_10x10',
                'causal_quest_8x8',
                'tolman_rewiring_8x8',
                'full_stack_survival_8x8'
            ];
            const results = {};
            for (const p of targets) {
                sel.value = p;
                sel.dispatchEvent(new Event('change'));
                for (let k = 0; k < 30; k++) {
                    await new Promise((r) => setTimeout(r, 120));
                    if (app.latestFrame.telemetry.preset === p) break;
                }
                app.petriView.render(true);
                results[p] = {
                    preset: app.latestFrame.telemetry.preset,
                    grid_n: app.latestFrame.telemetry.maze_grid_n,
                    interior_walls: app.latestFrame.telemetry.interior_walls,
                    glErr: app.petriView.gl ? app.petriView.gl.getError() : -1,
                };
            }
            return results;
        })()""")
        for p_k, info_p in preset_ui.items():
            _require(info_p["preset"] == p_k, f"UI preset switch failed for {p_k}: {info_p}")
            if p_k == "grand_gauntlet_10x10":
                _require(int(info_p["interior_walls"]) == 78, f"Expected 78 walls on 10x10, got {info_p}")
            else:
                _require(44 <= int(info_p["interior_walls"]) <= 54, f"Unexpected 8x8 wall count on {p_k}: {info_p}")
            if int(info_p["glErr"]) != 0:
                webgl_errors.append(f"Preset {p_k} glErr={info_p['glErr']}")

    return {
        "clean_preview_png": str(out_clean_png),
        "inspector_preview_png": str(out_inspector_png) if out_inspector_png else None,
        "clean_lab_diag": clean_diag,
        "inspector_diag": insp_diag,
        "inspector_closed_again": bool(closed_again),
        "ui_new_maze_diff": nm_ui,
        "ui_presets_verified": preset_ui,
        "chrome_console_errors": len(console_errors),
        "chrome_page_errors": len(page_errors),
        "chrome_webgl_errors": len(webgl_errors),
        "console_error_samples": console_errors[:5],
        "page_error_samples": page_errors[:5],
        "webgl_error_samples": webgl_errors[:5],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify Stage 8 d428 Observatory Security, Replay & Clean 2-Mode UI")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    parser.add_argument("--cdp-port", type=int, default=19426)
    parser.add_argument("--capture-preview", type=str, default=None)
    parser.add_argument("--capture-inspector", type=str, default=None)
    args = parser.parse_args(argv)
    _require(args.port not in FORBIDDEN_PORTS, f"Forbidden port: {args.port}")

    lock_before = verify_prereg_lock()
    ast_audit = verify_ast_hygiene()

    replay_info = generate_stage8_replay(seed=DEFAULT_SEED)
    _require(bool(replay_info["d414_schema_valid"]) and replay_info["n_frames"] == 120, "120/120 d414 replay failed")
    replay_path = Path(replay_info["replay_path"])

    srv_cmd = [
        sys.executable,
        str(_STUDY_DIR / "d428_server.py"),
        "--host", "127.0.0.1",
        "--port", str(args.port),
        "--seed", str(DEFAULT_SEED),
        "--preset", DEFAULT_PRESET,
        "--paused",
    ]
    srv = subprocess.Popen(srv_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    chrome_proc = None
    prof_dir = Path(tempfile.mkdtemp(prefix="d428_cdp_", dir="/tmp"))
    try:
        health = None
        for _ in range(48):
            try:
                health = _http_get_json(f"http://127.0.0.1:{args.port}/api/health")
                if health.get("ok"):
                    break
            except Exception:
                time.sleep(0.25)
        _require(health is not None and bool(health.get("ok")), f"d428_server failed to become healthy on 127.0.0.1:{args.port}")

        sec_info = asyncio.run(_run_security_and_functional_suite(args.port, replay_path))
        _require(
            sec_info["security_passed_count"] == sec_info["security_total_count"] == 10,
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
            chrome_info = asyncio.run(
                _cdp_verify_and_capture(
                    args.port,
                    args.cdp_port,
                    Path(args.capture_preview),
                    Path(args.capture_inspector) if args.capture_inspector else None,
                )
            )
            _require(chrome_info["chrome_console_errors"] == 0, f"Console errors: {chrome_info['console_error_samples']}")
            _require(chrome_info["chrome_page_errors"] == 0, f"Page errors: {chrome_info['page_error_samples']}")
            _require(chrome_info["chrome_webgl_errors"] == 0, f"WebGL errors: {chrome_info['webgl_error_samples']}")

        lock_after = verify_prereg_lock()
        out = {
            "port": int(args.port),
            "prereg_lock_before": lock_before,
            "prereg_lock_after": lock_after,
            "ast_hygiene": ast_audit,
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

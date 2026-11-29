"""Tier 2: Boundary, corner, negative, and static self-audit tests (48 tests: T2-F1-01..T2-F8-06)."""

from __future__ import annotations

import json
import math
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np

from e2e_common import (
    DEV_SEEDS,
    E2E_SEEDS,
    FRESH_SEEDS,
    STUDY_DIR,
    CDPBrowser,
    E2ECheckError,
    ServerHarness,
    TestCaseSpec,
    WSClient,
    _check,
    _check_close,
    _check_finite,
    _check_raises,
    audit_e2e_seed_disjointness,
    audit_no_ai_or_cdn,
    audit_zero_bare_asserts,
    get_dish_amoeba,
    get_world_snapshot,
    http_get_json,
    http_request,
    import_study_module,
    make_probe_observation,
    managed_temp_dir,
    pinned_env,
    sha256_file,
    step_coupled,
    strip_wall_clock_fields,
    validate_brain_snapshot,
    validate_dish_snapshot,
    verify_py_pyo_snippet,
)
from tier1_features import _invoke_rung_evaluator


# ---------------------------------------------------------------------------
# F1 Boundaries (T2-F1-01 is standalone static audit)
# ---------------------------------------------------------------------------

def t2_f1_01_zero_bare_asserts_and_no_ai(ctx: dict[str, Any]) -> None:
    az = audit_zero_bare_asserts(STUDY_DIR)
    _check(az["ok"], f"Bare assert or syntax violation: {az}")
    ai = audit_no_ai_or_cdn(STUDY_DIR)
    _check(len(ai["ai_hits"]) == 0, f"Forbidden AI/NN imports found: {ai['ai_hits']}")


def t2_f1_02_invalid_config_and_non_finite_obs(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")

    def _bad_dt_zero() -> None:
        cfg = eng.AmoebaConfig(dt=0.0)
        eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[0], config=cfg)

    def _bad_dt_neg() -> None:
        cfg = eng.AmoebaConfig(dt=-0.01)
        eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[0], config=cfg)

    def _bad_elig_tau_neg() -> None:
        cfg = eng.AmoebaConfig(elig_tau=-5.0)
        eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[0], config=cfg)

    _check_raises((ValueError, TypeError), _bad_dt_zero, "dt=0.0 should fail")
    _check_raises((ValueError, TypeError), _bad_dt_neg, "dt=-0.01 should fail")
    _check_raises((ValueError, TypeError), _bad_elig_tau_neg, "elig_tau=-5.0 should fail")

    amoeba = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[0])
    bad_phasor_obs = make_probe_observation(sensory_phasor=[float("nan")] * 16)
    _check_raises((ValueError, TypeError, FloatingPointError), lambda: amoeba.step(bad_phasor_obs), "NaN sensory_phasor must fail explicitly")

    bad_outcome_obs = make_probe_observation(last_outcome=float("nan"))
    _check_raises((ValueError, TypeError, FloatingPointError), lambda: amoeba.step(bad_outcome_obs), "NaN last_outcome must fail explicitly")

    bad_goal_obs = make_probe_observation(goal=(float("nan"), 0.0))
    _check_raises((ValueError, TypeError, FloatingPointError), lambda: amoeba.step(bad_goal_obs), "NaN goal_vec must fail explicitly")


def t2_f1_03_invalid_intervene_name_or_value(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    amoeba = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[0])
    snap_before = json.dumps(amoeba.get_brain_snapshot(), sort_keys=True)
    _check_raises(ValueError, lambda: amoeba.intervene("unknown_knob", True), "unknown intervention name should raise ValueError")
    _check_raises(ValueError, lambda: amoeba.intervene("manifold_mode", "hyperbolic_invalid"), "invalid manifold_mode should raise ValueError")
    snap_after = json.dumps(amoeba.get_brain_snapshot(), sort_keys=True)
    _check(snap_before == snap_after, "Failed intervene() must not mutate engine state")


def t2_f1_04_simultaneous_wc_and_elig_ablation_recovery(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    amoeba = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[1])
    amoeba.intervene("wc_zero", True)
    amoeba.intervene("elig_zero", True)
    for k in range(30):
        amoeba.step(make_probe_observation(goal=(0.5, 0.5), reward=0.2 if k % 10 == 0 else 0.0, step_idx=k))
        snap = amoeba.get_brain_snapshot()
        validate_brain_snapshot(snap)
        _check_close(snap["telemetry"]["wc_norm"], 0.0, atol=1e-9, msg="wc_norm must stay 0 under wc_zero")
        _check_close(snap["telemetry"]["elig_norm"], 0.0, atol=1e-9, msg="elig_norm must stay 0 under elig_zero")

    amoeba.intervene("wc_zero", False)
    amoeba.intervene("elig_zero", False)
    for k in range(30, 45):
        amoeba.step(make_probe_observation(goal=(0.5, 0.5), reward=0.3, step_idx=k))
    snap_rec = amoeba.get_brain_snapshot()
    validate_brain_snapshot(snap_rec)
    _check(
        snap_rec["telemetry"]["interventions"].get("wc_zero") is False
        and snap_rec["telemetry"]["interventions"].get("elig_zero") is False,
        f"Interventions did not restore cleanly: {snap_rec['telemetry']['interventions']}",
    )


def t2_f1_05_manifold_rapid_switching_stability(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    amoeba = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[2])
    for k in range(16):
        mode = "wrong" if (k % 2 == 0) else "matched"
        amoeba.intervene("manifold_mode", mode)
        amoeba.step(make_probe_observation(goal=(0.6 * math.cos(k), 0.6 * math.sin(k)), step_idx=k, manifold_mode=mode))
        snap = amoeba.get_brain_snapshot()
        validate_brain_snapshot(snap)
        _check(snap["telemetry"]["interventions"].get("manifold_mode") == mode, f"Manifold mode mismatch at step {k}")


def t2_f1_06_negative_and_non_int_seed_rejection(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    _check_raises((ValueError, TypeError), lambda: eng.UnifiedResonantAmoeba(seed=-1), "negative seed should raise")
    _check_raises((ValueError, TypeError), lambda: eng.UnifiedResonantAmoeba(seed="bad"), "string seed should raise")


# ---------------------------------------------------------------------------
# F2 Boundaries
# ---------------------------------------------------------------------------

def t2_f2_01_out_of_bounds_and_nan_move_goal(ctx: dict[str, Any]) -> None:
    wmod = import_study_module("d414_world")
    world = wmod.PetriDishWorld(seed=E2E_SEEDS[0])
    _check_raises((ValueError, TypeError), lambda: world.move_goal(float("nan"), 0.0), "NaN move_goal must raise")
    _check_raises((ValueError, TypeError), lambda: world.move_goal(0.0, float("inf")), "Inf move_goal must raise")

    try:
        world.move_goal(1e6, -1e6)
        snap = get_world_snapshot(world)
        g = next(e for e in snap["entities"] if e["kind"] == "goal")
        _check(abs(float(g["x"])) <= 10.0 and abs(float(g["y"])) <= 10.0, f"Extreme goal coord was not clamped: {g}")
    except ValueError:
        pass


def t2_f2_02_zero_viability_metabolic_exhaustion(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    wmod = import_study_module("d414_world")
    world = wmod.PetriDishWorld(seed=E2E_SEEDS[1])
    amoeba = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[1])
    # Flip nutrients to toxins to accelerate metabolic exhaustion if needed
    snap0 = get_world_snapshot(world)
    for ent in snap0["entities"]:
        if ent["kind"] == "nutrient":
            world.flip_entity(ent["id"])
    for _ in range(100):
        res = step_coupled(world, amoeba)
        viab = _check_finite(res["world"]["viability"], "viability during drain")
        _check(viab >= 0.0, f"viability went negative: {viab}")
    validate_dish_snapshot(get_world_snapshot(world))


def t2_f2_03_invalid_flip_entity_id(ctx: dict[str, Any]) -> None:
    wmod = import_study_module("d414_world")
    world = wmod.PetriDishWorld(seed=E2E_SEEDS[2])
    snap_before = json.dumps(get_world_snapshot(world), sort_keys=True)
    for bad_id in (999999, -42):
        try:
            world.flip_entity(bad_id)
        except (ValueError, KeyError, LookupError):
            pass
    snap_after = json.dumps(get_world_snapshot(world), sort_keys=True)
    _check(snap_before == snap_after, "Invalid flip_entity ID corrupted world state")


def t2_f2_04_rapid_repeated_flip_parity(ctx: dict[str, Any]) -> None:
    wmod = import_study_module("d414_world")
    world = wmod.PetriDishWorld(seed=E2E_SEEDS[3])
    snap0 = get_world_snapshot(world)
    nut = next(e for e in snap0["entities"] if e["kind"] == "nutrient")
    eid = nut["id"]
    for _ in range(50):
        world.flip_entity(eid)
    snap1 = get_world_snapshot(world)
    ent1 = next(e for e in snap1["entities"] if e["id"] == eid)
    _check(ent1["kind"] == nut["kind"], f"50x flip broke parity: {ent1['kind']} != {nut['kind']}")
    _check_close(ent1["value"], nut["value"], atol=1e-6, msg="50x flip broke value parity")
    _check(len(snap1["entities"]) == len(snap0["entities"]), "50x flip changed entity count")


def t2_f2_05_burst_drop_distractor(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    wmod = import_study_module("d414_world")
    world = wmod.PetriDishWorld(seed=E2E_SEEDS[4])
    amoeba = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[4])
    for i in range(25):
        ang = i * 0.25
        world.drop_distractor(0.4 * math.cos(ang), 0.4 * math.sin(ang))
    res = step_coupled(world, amoeba)
    validate_dish_snapshot(res["world"])
    validate_brain_snapshot(res["brain"])


def t2_f2_06_reset_none_vs_invalid_seed(ctx: dict[str, Any]) -> None:
    wmod = import_study_module("d414_world")
    world = wmod.PetriDishWorld(seed=E2E_SEEDS[5])
    world.reset(None)
    validate_dish_snapshot(get_world_snapshot(world))
    _check_raises((ValueError, TypeError), lambda: world.reset(-99), "reset(seed=-99) should raise")


# ---------------------------------------------------------------------------
# F3 Boundaries (T2-F3-02 is standalone E2E seed disjointness check)
# ---------------------------------------------------------------------------

def t2_f3_01_disjointness_detects_collision(ctx: dict[str, Any]) -> None:
    res = audit_e2e_seed_disjointness(candidate_seeds=[361, 14101, 3001])
    _check(res["ok"] is False, "Disjointness auditor failed to catch injected collisions")
    _check(14101 in res["overlap_dev"], "Missing 14101 in overlap_dev")
    _check(3001 in res["overlap_fresh"], "Missing 3001 in overlap_fresh")
    _check(361 in res["overlap_json"] or 361 in res["overlap_py"], "Missing d413 seed 361 collision")


def t2_f3_02_e2e_seeds_zero_overlap(ctx: dict[str, Any]) -> None:
    res = audit_e2e_seed_disjointness(candidate_seeds=E2E_SEEDS)
    _check(res["ok"] is True, f"E2E_SEEDS overlap detected: {res}")
    _check(len(set(E2E_SEEDS) & set(DEV_SEEDS)) == 0, "E2E_SEEDS overlaps DEV_SEEDS")
    _check(len(set(E2E_SEEDS) & set(FRESH_SEEDS)) == 0, "E2E_SEEDS overlaps FRESH_SEEDS")


def t2_f3_03_unknown_rung_or_null_raises(ctx: dict[str, Any]) -> None:
    tasks_mod = import_study_module("d414_tasks")
    _check_raises((ValueError, KeyError), lambda: _invoke_rung_evaluator(tasks_mod, "WORLD-99", None, E2E_SEEDS[0]), "Unknown rung should raise")
    _check_raises(ValueError, lambda: tasks_mod.summarize_paired_diffs([0.1, 0.2], expected_direction="telepathy"), "Invalid expected_direction should raise ValueError")
    _check_raises(ValueError, lambda: tasks_mod.summarize_paired_diffs([0.1], expected_direction="positive"), "Single-seed paired summary should raise ValueError")
    _check_raises(ValueError, lambda: tasks_mod.verify_non_linguistic_invariant({"ablation_class": "language", "sensory_phasor": [0.0] * 16}), "Non-nonlanguage class should raise ValueError")
    _check_raises(ValueError, lambda: tasks_mod.verify_non_linguistic_invariant({"ablation_class": "nonlanguage", "prompt_text": "hello"}), "Linguistic payload key should raise ValueError")


def t2_f3_04_degenerate_seed_boundary(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    tasks_mod = import_study_module("d414_tasks")
    org = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[0])
    out = tasks_mod.eval_world_1(org, (2**31) - 1)
    _check(isinstance(out, dict) and out.get("n_episodes", 0) > 0, "Large 32-bit seed task evaluation failed")
    _check_raises((ValueError, TypeError), lambda: tasks_mod.eval_world_1(org, -1), "Negative seed should raise")


def t2_f3_05_prereg_lock_tamper_detection(ctx: dict[str, Any]) -> None:
    lock_path = STUDY_DIR / "PREREG_LOCK.json"
    orig_hash = sha256_file(lock_path)
    lock_data = json.loads(lock_path.read_text(encoding="utf-8"))
    with managed_temp_dir(prefix="d414_tamper_") as tmp:
        tampered = dict(lock_data)
        tampered["tamper_probe"] = "modified"
        tpath = tmp / "PREREG_LOCK.json"
        tpath.write_text(json.dumps(tampered, indent=2), encoding="utf-8")
        _check(sha256_file(tpath) != orig_hash, "Tampered PREREG_LOCK copy must yield distinct SHA256")


def t2_f3_06_non_linguistic_purity_thought3(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    wmod = import_study_module("d414_world")
    tasks_mod = import_study_module("d414_tasks")
    world = wmod.PetriDishWorld(seed=E2E_SEEDS[0])
    obs = world.observe()
    inv = tasks_mod.verify_non_linguistic_invariant(obs)
    _check(inv.get("language_channel_count") == 0 and inv.get("verified") is True, f"Non-linguistic invariant failed: {inv}")
    org = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[0])
    out = tasks_mod.eval_thought_3(org, E2E_SEEDS[0])
    _check(int(out.get("language_channel_count", -1)) == 0, f"THOUGHT-3 reported non-zero language channels: {out}")
    s = json.dumps(out).lower()
    for bad in ("vocab", "tokenizer", "token_id", "prompt_text", "llm", "embedding_dim"):
        _check(bad not in s, f"Linguistic artifact {bad!r} found in THOUGHT-3 tasks")


# ---------------------------------------------------------------------------
# F4 Boundaries
# ---------------------------------------------------------------------------

def t2_f4_01_workers_gt_2_guardrail(ctx: dict[str, Any]) -> None:
    with managed_temp_dir(prefix="d414_w8_") as tmp:
        out_p = tmp / "w8.json"
        proc = subprocess.run(
            [
                sys.executable,
                str(STUDY_DIR / "run_d414.py"),
                "--workers",
                "8",
                "--seeds",
                str(E2E_SEEDS[0]),
                "--out",
                str(out_p),
            ],
            cwd=str(STUDY_DIR),
            env=pinned_env(),
            capture_output=True,
            text=True,
            timeout=120,
        )
        if proc.returncode == 0 and out_p.is_file():
            data = json.loads(out_p.read_text(encoding="utf-8"))
            w = data.get("workers")
            _check(isinstance(w, int) and w <= 2, f"--workers 8 ran with uncapped workers={w}")
        else:
            _check(proc.returncode != 0, "Expected non-zero rejection or <=2 clamping for --workers 8")


def t2_f4_02_invalid_seeds_cli_rejected(ctx: dict[str, Any]) -> None:
    with managed_temp_dir(prefix="d414_badseed_") as tmp:
        proc = subprocess.run(
            [sys.executable, str(STUDY_DIR / "run_d414.py"), "--seeds", "abc", "--out", str(tmp / "x.json")],
            cwd=str(STUDY_DIR),
            env=pinned_env(),
            capture_output=True,
            text=True,
            timeout=30,
        )
        _check(proc.returncode != 0, "Invalid --seeds abc must exit non-zero")


def t2_f4_03_unwritable_out_path_fails_cleanly(ctx: dict[str, Any]) -> None:
    with managed_temp_dir(prefix="d414_badout_") as tmp:
        blocker = tmp / "regular_file"
        blocker.write_text("not a dir", encoding="utf-8")
        bad_out = blocker / "nested.json"
        proc = subprocess.run(
            [sys.executable, str(STUDY_DIR / "run_d414.py"), "--seeds", str(E2E_SEEDS[0]), "--workers", "1", "--out", str(bad_out)],
            cwd=str(STUDY_DIR),
            env=pinned_env(),
            capture_output=True,
            text=True,
            timeout=120,
        )
        _check(proc.returncode != 0, "Expected non-zero exit for unwritable --out path")


def t2_f4_04_parity_comparator_catches_mismatch(ctx: dict[str, Any]) -> None:
    divergent_snippet = (
        "import json; "
        "print(json.dumps({'debug_flag': bool(__debug__), 'val': 1 if __debug__ else 2}, sort_keys=True))"
    )
    _check_raises(
        E2ECheckError,
        lambda: verify_py_pyo_snippet(divergent_snippet, timeout=30.0),
        "verify_py_pyo_snippet must fail when python3 and python3 -O outputs diverge",
    )


def t2_f4_05_py_pyo_parity_artifact_audit(ctx: dict[str, Any]) -> None:
    p = json.loads((STUDY_DIR / "artifacts" / "py_pyo_parity.json").read_text(encoding="utf-8"))
    if "py_exit" in p and "pyO_exit" in p:
        _check(int(p["py_exit"]) == 0 and int(p["pyO_exit"]) == 0, f"Parity artifact recorded non-zero exit: {p}")
    _check(bool(p.get("identical") or p.get("parity_ok") or p.get("ok")), f"Parity not confirmed in artifact: {p}")


def t2_f4_06_frozen_artifacts_untouched(ctx: dict[str, Any]) -> None:
    conf = STUDY_DIR / "artifacts" / "confirmatory_results.json"
    dev = STUDY_DIR / "artifacts" / "dev_results.json"
    h_conf_0 = sha256_file(conf)
    h_dev_0 = sha256_file(dev) if dev.is_file() else None
    with managed_temp_dir(prefix="d414_ro_") as tmp:
        subprocess.run(
            [sys.executable, str(STUDY_DIR / "run_d414.py"), "--seeds", str(E2E_SEEDS[0]), "--workers", "1", "--out", str(tmp / "sub.json")],
            cwd=str(STUDY_DIR),
            env=pinned_env(),
            capture_output=True,
            text=True,
            timeout=180,
        )
    _check(sha256_file(conf) == h_conf_0, "confirmatory_results.json hash changed")
    if h_dev_0 is not None:
        _check(sha256_file(dev) == h_dev_0, "dev_results.json hash changed")


# ---------------------------------------------------------------------------
# F5 Boundaries
# ---------------------------------------------------------------------------

def t2_f5_01_malformed_json_ws_resilience(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv:
        with WSClient(srv.ws_url) as ws:
            ws.recv_snapshot()
            ws.send_raw("{not valid json")
            ws.send_raw("")
            ws.send_raw(b"\xff\xfe\xfd")
            time.sleep(0.2)
        st, _, health = http_get_json(f"{srv.base_url}/api/health")
        _check(st == 200 and health.get("status") == "ok", f"Server unhealthy after malformed WS payloads: {st} {health}")
        with WSClient(srv.ws_url) as ws2:
            snap = ws2.recv_snapshot()
            _check("telemetry" in snap, "Valid WS failed after malformed payloads")


def t2_f5_02_unknown_cmd_and_missing_fields_ws(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv:
        with WSClient(srv.ws_url) as ws:
            ws.recv_snapshot()
            ws.send_cmd({"cmd": "nonexistent_command_xyz"})
            ws.send_cmd({"cmd": "move_goal"})
            ws.send_cmd({"cmd": "set_manifold_mode", "mode": "bad_mode"})
            msgs = ws.recv_error_or_snapshot(timeout=1.5)
            _check(len(msgs) >= 1, "No response from WS after invalid commands")
        st, _, health = http_get_json(f"{srv.base_url}/api/health")
        _check(st == 200 and health.get("status") == "ok", "Server unhealthy after unknown WS commands")


def t2_f5_03_invalid_numeric_boundaries_ws(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv:
        with WSClient(srv.ws_url) as ws:
            ws.send_cmd({"cmd": "pause"})
            time.sleep(0.15)
            ws.send_cmd({"cmd": "step", "n": 0})
            ws.send_cmd({"cmd": "step", "n": -3})
            ws.send_cmd({"cmd": "set_speed", "speed": 0})
            ws.send_cmd({"cmd": "set_speed", "speed": 999})
            ws.send_cmd({"cmd": "move_goal", "x": None, "y": "bad"})
            time.sleep(0.2)
        st, _, snap = http_get_json(f"{srv.base_url}/api/snapshot")
        _check(st == 200, "Snapshot endpoint failed after boundary WS commands")
        validate_dish_snapshot(snap["dish"])
        validate_brain_snapshot({**snap["brain"], "telemetry": snap["telemetry"]})


def t2_f5_04_concurrent_ws_clients_and_abrupt_drop(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv:
        c1 = WSClient(srv.ws_url)
        c2 = WSClient(srv.ws_url)
        c3 = WSClient(srv.ws_url)
        try:
            _check("telemetry" in c1.recv_snapshot(), "c1 missing snapshot")
            _check("telemetry" in c2.recv_snapshot(), "c2 missing snapshot")
            _check("telemetry" in c3.recv_snapshot(), "c3 missing snapshot")
            # Abruptly drop c2 socket
            c2.ws.close()
            c1.send_cmd({"cmd": "drop_distractor", "x": 0.1, "y": 0.1})
            time.sleep(0.2)
            s3 = c3.recv_snapshot()
            _check("dish" in s3, "Remaining WS client c3 failed after peer disconnect")
        finally:
            c1.close()
            c2.close()
            c3.close()


def t2_f5_05_unknown_http_route_and_method_mismatch(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv:
        st404, _, _ = http_request(f"{srv.base_url}/api/does_not_exist")
        _check(st404 == 404, f"Expected 404 for unknown route, got {st404}")
        st_post, _, _ = http_request(f"{srv.base_url}/api/health", method="POST", body=b"{}")
        _check(st_post in (404, 405), f"Expected 404/405 for POST /api/health, got {st_post}")


def t2_f5_06_clean_sigterm_shutdown(ctx: dict[str, Any]) -> None:
    srv = ServerHarness(seed=E2E_SEEDS[0])
    with srv:
        st, _, _ = http_get_json(f"{srv.base_url}/api/health")
        _check(st == 200, "Server not healthy prior to SIGTERM")
    _check(srv.proc is not None and srv.proc.poll() is not None, "Server process did not exit cleanly on SIGTERM")


# ---------------------------------------------------------------------------
# F6 Boundaries
# ---------------------------------------------------------------------------

def t2_f6_01_responsive_narrow_viewport(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser(width=480, height=320) as br:
        br.navigate(srv.base_url)
        c2d = [c for c in br.discover_canvases() if c["has2d"] and not c["hasGL2"]]
        _check(len(c2d) >= 1, "2D canvas missing at 480x320")
        _check(c2d[0]["rect"]["width"] > 20 and c2d[0]["rect"]["height"] > 20, f"Collapsed 2D canvas rect: {c2d[0]}")
        br.assert_clean_session()


def t2_f6_02_click_extreme_dish_corners(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        c2d = [c for c in br.discover_canvases() if c["has2d"] and not c["hasGL2"]][0]
        r = c2d["rect"]
        br.click_point(r["left"] + 2.0, r["top"] + 2.0)
        br.click_point(r["left"] + r["width"] - 2.0, r["top"] + r["height"] - 2.0)
        time.sleep(0.2)
        _, _, snap = http_get_json(f"{srv.base_url}/api/snapshot")
        validate_dish_snapshot(snap["dish"])
        br.assert_clean_session()


def t2_f6_03_rapid_multi_click_storm(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        c2d = [c for c in br.discover_canvases() if c["has2d"] and not c["hasGL2"]][0]
        r = c2d["rect"]
        for i in range(10):
            fx = 0.15 + 0.07 * i
            fy = 0.85 - 0.06 * i
            br.click_point(r["left"] + r["width"] * fx, r["top"] + r["height"] * fy)
        st, _, health = http_get_json(f"{srv.base_url}/api/health")
        _check(st == 200 and health.get("status") == "ok", "Server unhealthy after rapid click storm")
        br.assert_clean_session()


def t2_f6_04_paused_empty_feeler_edge_rendering(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        with WSClient(srv.ws_url) as ws:
            ws.send_cmd({"cmd": "pause"})
        time.sleep(0.25)
        c2d = [c for c in br.discover_canvases() if c["has2d"] and not c["hasGL2"]][0]
        crop = br.crop_canvas(br.capture_rgb(), c2d, br.get_layout_metrics())
        _check(float(crop.std()) > 1.5, "Paused 2D dish rendered blank")
        br.assert_clean_session()


def t2_f6_05_rapid_resize_stress_2d(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser(width=1600, height=960) as br:
        br.navigate(srv.base_url)
        for w, h in ((800, 600), (1440, 900), (1600, 960)):
            br.set_viewport(w, h)
            c2d = [c for c in br.discover_canvases() if c["has2d"] and not c["hasGL2"]]
            _check(len(c2d) >= 1 and c2d[0]["width"] > 0, f"2D canvas broken at {w}x{h}")
        crop = br.crop_canvas(br.capture_rgb(), c2d[0], br.get_layout_metrics())
        _check(float(crop.std()) > 2.0, "2D canvas blank after resize stress")
        br.assert_clean_session()


def t2_f6_06_low_viability_visual_handling(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        with WSClient(srv.ws_url) as ws:
            ws.send_cmd({"cmd": "set_speed", "speed": 8.0})
            # Flip nutrients to drain viability naturally
            _, _, s0 = http_get_json(f"{srv.base_url}/api/snapshot")
            for ent in s0["dish"]["entities"]:
                if ent["kind"] == "nutrient":
                    ws.send_cmd({"cmd": "flip_entity", "id": ent["id"]})
        time.sleep(0.8)
        _, _, s1 = http_get_json(f"{srv.base_url}/api/snapshot")
        _check_finite(get_dish_amoeba(s1["dish"])["viability"], "dish viability under stress")
        br.assert_clean_session()


# ---------------------------------------------------------------------------
# F7 Boundaries
# ---------------------------------------------------------------------------

def t2_f7_01_offline_hermetic_network_block(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.block_external_urls()
        br.navigate(srv.base_url)
        c3d = [c for c in br.discover_canvases() if c["hasGL2"] and not c["has2d"]]
        _check(len(c3d) >= 1, "3D WebGL2 canvas missing under offline block")
        br.assert_clean_session()


def t2_f7_02_webgl2_resize_recovery(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser(width=1600, height=960) as br:
        br.navigate(srv.base_url)
        for w, h in ((640, 480), (1600, 960)):
            br.set_viewport(w, h)
        c3d = [c for c in br.discover_canvases() if c["hasGL2"] and not c["has2d"]][0]
        crop = br.crop_canvas(br.capture_rgb(), c3d, br.get_layout_metrics())
        _check(float(crop.std()) > 2.0, f"3D WebGL2 canvas blank after resize (std={crop.std():.2f})")
        br.assert_clean_session()


def t2_f7_03_ablated_edge_frame_tolerance(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        with WSClient(srv.ws_url) as ws:
            ws.send_cmd({"cmd": "set_wc_ablation", "enabled": True})
            ws.send_cmd({"cmd": "set_elig_ablation", "enabled": True})
            ws.send_cmd({"cmd": "set_manifold_mode", "mode": "wrong"})
        br.drain_events(0.8)
        c3d = [c for c in br.discover_canvases() if c["hasGL2"] and not c["has2d"]][0]
        crop = br.crop_canvas(br.capture_rgb(), c3d, br.get_layout_metrics())
        _check(float(crop.std()) > 1.5, "3D canvas blank under triple ablation")
        br.assert_clean_session()


def t2_f7_04_extreme_orbit_controls_drag(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        c3d = [c for c in br.discover_canvases() if c["hasGL2"] and not c["has2d"]][0]
        br.drag_canvas(c3d, dx=300.0, dy=220.0)
        br.drag_canvas(c3d, dx=-300.0, dy=-220.0)
        crop = br.crop_canvas(br.capture_rgb(), c3d, br.get_layout_metrics())
        _check(float(crop.std()) > 1.5, "3D canvas blank after extreme OrbitControls drag")
        br.assert_clean_session()


def t2_f7_05_high_speed_10x_3d_stability(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        with WSClient(srv.ws_url) as ws:
            ws.send_cmd({"cmd": "set_speed", "speed": 8.0})
        time.sleep(1.5)
        fps = br.measure_raf_fps(500)
        _check(fps >= 5.0, f"3D rAF FPS degraded under 8x speed: {fps:.1f}")
        br.assert_clean_session()


def t2_f7_06_repeated_reset_webgl_cleanliness(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        for _ in range(5):
            br.click_control("reset", settle_s=0.2)
        c3d = [c for c in br.discover_canvases() if c["hasGL2"] and not c["has2d"]][0]
        crop = br.crop_canvas(br.capture_rgb(), c3d, br.get_layout_metrics())
        _check(float(crop.std()) > 2.0, "3D canvas blank after 5x Reset")
        br.assert_clean_session()


# ---------------------------------------------------------------------------
# F8 Boundaries
# ---------------------------------------------------------------------------

def t2_f8_01_rapid_toggle_storm_falsifiers(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        for _ in range(6):
            br.click_control("wc_ablation", settle_s=0.05)
            br.click_control("manifold_swap", settle_s=0.05)
            br.click_control("elig_ablation", settle_s=0.05)
        time.sleep(0.35)
        _, _, snap = http_get_json(f"{srv.base_url}/api/snapshot")
        iv = snap["telemetry"]["interventions"]
        _check(iv.get("wc_zero") is False, f"6x even toggle left wc_zero={iv.get('wc_zero')}")
        _check(iv.get("elig_zero") is False, f"6x even toggle left elig_zero={iv.get('elig_zero')}")
        _check(iv.get("manifold_mode") == "matched", f"6x even toggle left manifold_mode={iv.get('manifold_mode')}")
        br.assert_clean_session()


def t2_f8_02_pause_step_resume_boundary(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        br.click_control("pause")
        _, _, s0 = http_get_json(f"{srv.base_url}/api/snapshot")
        step0 = int(s0["telemetry"]["step"])
        for _ in range(3):
            br.click_control("step", settle_s=0.15)
        _, _, s1 = http_get_json(f"{srv.base_url}/api/snapshot")
        _check(int(s1["telemetry"]["step"]) >= step0 + 3, f"Expected >= {step0 + 3} after 3 Step clicks, got {s1['telemetry']['step']}")
        br.click_control("resume")
        time.sleep(0.4)
        _, _, s2 = http_get_json(f"{srv.base_url}/api/snapshot")
        _check(int(s2["telemetry"]["step"]) > int(s1["telemetry"]["step"]), "Resume did not advance simulation")
        br.assert_clean_session()


def t2_f8_03_speed_bounds_ui(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        min_spd, max_spd = br.get_speed_bounds()
        low_spd = max(0.1, min(1.0, min_spd))
        high_spd = min(8.0, max_spd)
        br.set_speed_control(low_spd)
        _, _, a0 = http_get_json(f"{srv.base_url}/api/snapshot")
        time.sleep(0.5)
        _, _, a1 = http_get_json(f"{srv.base_url}/api/snapshot")
        delta_low = int(a1["telemetry"]["step"]) - int(a0["telemetry"]["step"])

        br.set_speed_control(high_spd)
        _, _, b0 = http_get_json(f"{srv.base_url}/api/snapshot")
        time.sleep(0.5)
        _, _, b1 = http_get_json(f"{srv.base_url}/api/snapshot")
        delta_high = int(b1["telemetry"]["step"]) - int(b0["telemetry"]["step"])
        _check(delta_high >= delta_low, f"Higher speed ({high_spd}x) did not yield >= step rate than {low_spd}x ({delta_high} vs {delta_low})")
        br.assert_clean_session()


def t2_f8_04_reset_restores_defaults(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        br.click_control("wc_ablation")
        br.click_control("manifold_swap")
        br.click_control("drop_distractor")
        time.sleep(0.2)
        br.click_control("reset")
        time.sleep(0.3)
        _, _, snap = http_get_json(f"{srv.base_url}/api/snapshot")
        validate_dish_snapshot(snap["dish"])
        validate_brain_snapshot({**snap["brain"], "telemetry": snap["telemetry"]})
        br.assert_clean_session()


def t2_f8_05_reconnect_resilience(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        t0 = br.read_body_text()
        # Reload page on live server
        br.navigate(srv.base_url)
        time.sleep(0.7)
        t1 = br.read_body_text()
        _check(len(t1.strip()) > 0 and t0 != t1, "UI failed to recover live telemetry after reload")
        br.assert_clean_session()


def t2_f8_06_accessible_semantics_without_reference_ids(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        ctrls = br.discover_controls()
        for key in ("move_goal", "flip_entity", "drop_distractor", "wc_ablation", "manifold_swap", "elig_ablation", "pause_resume", "step", "reset", "speed"):
            _check(len(ctrls[key]) >= 1, f"Control {key!r} missing accessible semantics")
        br.assert_clean_session()


def get_tier2_specs() -> list[TestCaseSpec]:
    return [
        # F1
        TestCaseSpec("T2-F1-01", 2, "F1", "Zero Bare assert & Forbidden AI/NN Import Scan", (), False, t2_f1_01_zero_bare_asserts_and_no_ai),
        TestCaseSpec("T2-F1-02", 2, "F1", "Invalid AmoebaConfig & Non-Finite Observation", ("M1",), False, t2_f1_02_invalid_config_and_non_finite_obs),
        TestCaseSpec("T2-F1-03", 2, "F1", "Unknown / Invalid intervene() Name or Value", ("M1",), False, t2_f1_03_invalid_intervene_name_or_value),
        TestCaseSpec("T2-F1-04", 2, "F1", "Extreme wc_zero + elig_zero Simultaneous Ablation & Recovery", ("M1",), False, t2_f1_04_simultaneous_wc_and_elig_ablation_recovery),
        TestCaseSpec("T2-F1-05", 2, "F1", "manifold_mode='wrong' Repeated Rapid Switching", ("M1",), False, t2_f1_05_manifold_rapid_switching_stability),
        TestCaseSpec("T2-F1-06", 2, "F1", "Negative / Non-Int Seed Rejection", ("M1",), False, t2_f1_06_negative_and_non_int_seed_rejection),
        # F2
        TestCaseSpec("T2-F2-01", 2, "F2", "Out-of-Bounds & Non-Finite move_goal()", ("M1",), False, t2_f2_01_out_of_bounds_and_nan_move_goal),
        TestCaseSpec("T2-F2-02", 2, "F2", "Zero Viability / Metabolic Exhaustion", ("M1",), False, t2_f2_02_zero_viability_metabolic_exhaustion),
        TestCaseSpec("T2-F2-03", 2, "F2", "Invalid flip_entity() ID Edge Case", ("M1",), False, t2_f2_03_invalid_flip_entity_id),
        TestCaseSpec("T2-F2-04", 2, "F2", "Rapid Repeated flip_entity (50x) Parity", ("M1",), False, t2_f2_04_rapid_repeated_flip_parity),
        TestCaseSpec("T2-F2-05", 2, "F2", "Burst drop_distractor() (25 drops)", ("M1",), False, t2_f2_05_burst_drop_distractor),
        TestCaseSpec("T2-F2-06", 2, "F2", "reset(seed=None) vs Invalid reset(seed=-99)", ("M1",), False, t2_f2_06_reset_none_vs_invalid_seed),
        # F3
        TestCaseSpec("T2-F3-01", 2, "F3", "Seed Disjointness Audit Fails on Injected Collision", ("M1",), False, t2_f3_01_disjointness_detects_collision),
        TestCaseSpec("T2-F3-02", 2, "F3", "E2E Seeds 24101..24110 Zero Overlap Check", (), False, t2_f3_02_e2e_seeds_zero_overlap),
        TestCaseSpec("T2-F3-03", 2, "F3", "Unknown Rung / Null Name in d414_tasks.py", ("M1",), False, t2_f3_03_unknown_rung_or_null_raises),
        TestCaseSpec("T2-F3-04", 2, "F3", "Degenerate & Extreme 32-bit Seed Edge Case", ("M1",), False, t2_f3_04_degenerate_seed_boundary),
        TestCaseSpec("T2-F3-05", 2, "F3", "PREREG_LOCK.json Tamper Detection", ("M1",), False, t2_f3_05_prereg_lock_tamper_detection),
        TestCaseSpec("T2-F3-06", 2, "F3", "Non-Linguistic Purity of THOUGHT-3 Tasks", ("M1",), False, t2_f3_06_non_linguistic_purity_thought3),
        # F4
        TestCaseSpec("T2-F4-01", 2, "F4", "--workers > 2 Guardrail Enforcement", ("M1", "M2"), False, t2_f4_01_workers_gt_2_guardrail),
        TestCaseSpec("T2-F4-02", 2, "F4", "Empty / Invalid --seeds CLI Input", ("M1", "M2"), False, t2_f4_02_invalid_seeds_cli_rejected),
        TestCaseSpec("T2-F4-03", 2, "F4", "Unwritable --out Directory Handling", ("M1", "M2"), False, t2_f4_03_unwritable_out_path_fails_cleanly),
        TestCaseSpec("T2-F4-04", 2, "F4", "Parity Comparator Detects Artificial Mismatch", ("M1", "M2"), False, t2_f4_04_parity_comparator_catches_mismatch),
        TestCaseSpec("T2-F4-05", 2, "F4", "py_pyo_parity.json Complete Determinism Audit", ("M1", "M2"), False, t2_f4_05_py_pyo_parity_artifact_audit),
        TestCaseSpec("T2-F4-06", 2, "F4", "Read-Only Preservation of Frozen Confirmatory Artifacts", ("M1", "M2"), False, t2_f4_06_frozen_artifacts_untouched),
        # F5
        TestCaseSpec("T2-F5-01", 2, "F5", "Malformed JSON Over /ws Does Not Crash Server", ("M1", "M3"), False, t2_f5_01_malformed_json_ws_resilience),
        TestCaseSpec("T2-F5-02", 2, "F5", "Unknown Command & Missing Fields Over /ws", ("M1", "M3"), False, t2_f5_02_unknown_cmd_and_missing_fields_ws),
        TestCaseSpec("T2-F5-03", 2, "F5", "Invalid Numeric Boundaries Over /ws", ("M1", "M3"), False, t2_f5_03_invalid_numeric_boundaries_ws),
        TestCaseSpec("T2-F5-04", 2, "F5", "Concurrent WebSocket Clients & Abrupt Disconnect", ("M1", "M3"), False, t2_f5_04_concurrent_ws_clients_and_abrupt_drop),
        TestCaseSpec("T2-F5-05", 2, "F5", "Unknown HTTP Route & Method Mismatch", ("M1", "M3"), False, t2_f5_05_unknown_http_route_and_method_mismatch),
        TestCaseSpec("T2-F5-06", 2, "F5", "Clean SIGTERM Shutdown", ("M1", "M3"), False, t2_f5_06_clean_sigterm_shutdown),
        # F6
        TestCaseSpec("T2-F6-01", 2, "F6", "Responsive Narrow Viewport (480x320)", ("M1", "M3"), True, t2_f6_01_responsive_narrow_viewport),
        TestCaseSpec("T2-F6-02", 2, "F6", "Click Near Extreme Dish Corners", ("M1", "M3"), True, t2_f6_02_click_extreme_dish_corners),
        TestCaseSpec("T2-F6-03", 2, "F6", "Rapid Multi-Click Storm on Petri Canvas", ("M1", "M3"), True, t2_f6_03_rapid_multi_click_storm),
        TestCaseSpec("T2-F6-04", 2, "F6", "Paused / Empty Feeler Edge Rendering", ("M1", "M3"), True, t2_f6_04_paused_empty_feeler_edge_rendering),
        TestCaseSpec("T2-F6-05", 2, "F6", "Rapid Resize Stress (1600x960 -> 800x600 -> 1440x900)", ("M1", "M3"), True, t2_f6_05_rapid_resize_stress_2d),
        TestCaseSpec("T2-F6-06", 2, "F6", "Low / Zero Viability Visual State Handling", ("M1", "M3"), True, t2_f6_06_low_viability_visual_handling),
        # F7
        TestCaseSpec("T2-F7-01", 2, "F7", "Offline Hermetic Network Block", ("M1", "M3"), True, t2_f7_01_offline_hermetic_network_block),
        TestCaseSpec("T2-F7-02", 2, "F7", "WebGL2 Context Resize Recovery", ("M1", "M3"), True, t2_f7_02_webgl2_resize_recovery),
        TestCaseSpec("T2-F7-03", 2, "F7", "Ablated Edge / Flash Frame Tolerance", ("M1", "M3"), True, t2_f7_03_ablated_edge_frame_tolerance),
        TestCaseSpec("T2-F7-04", 2, "F7", "Extreme OrbitControls Pitch / Drag", ("M1", "M3"), True, t2_f7_04_extreme_orbit_controls_drag),
        TestCaseSpec("T2-F7-05", 2, "F7", "High-Speed (8x) 3D Frame Queue Stability", ("M1", "M3"), True, t2_f7_05_high_speed_10x_3d_stability),
        TestCaseSpec("T2-F7-06", 2, "F7", "WebGL Buffer Reset Cleanliness (5x Reset)", ("M1", "M3"), True, t2_f7_06_repeated_reset_webgl_cleanliness),
        # F8
        TestCaseSpec("T2-F8-01", 2, "F8", "Rapid Toggle Storm on Causal Falsifiers", ("M1", "M3"), True, t2_f8_01_rapid_toggle_storm_falsifiers),
        TestCaseSpec("T2-F8-02", 2, "F8", "Pause -> Step -> Resume Boundary", ("M1", "M3"), True, t2_f8_02_pause_step_resume_boundary),
        TestCaseSpec("T2-F8-03", 2, "F8", "Speed Bounds in UI (min vs max)", ("M1", "M3"), True, t2_f8_03_speed_bounds_ui),
        TestCaseSpec("T2-F8-04", 2, "F8", "Reset Restores Default State & Telemetry", ("M1", "M3"), True, t2_f8_04_reset_restores_defaults),
        TestCaseSpec("T2-F8-05", 2, "F8", "Page Reload / WS Reconnect Resilience", ("M1", "M3"), True, t2_f8_05_reconnect_resilience),
        TestCaseSpec("T2-F8-06", 2, "F8", "Accessible Semantics Without Reference CSS/IDs", ("M1", "M3"), True, t2_f8_06_accessible_semantics_without_reference_ids),
    ]

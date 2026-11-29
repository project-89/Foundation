"""Tier 4: Real-world end-to-end application scenarios (7 scenarios: T4-01..T4-07)."""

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
    E2E_SEEDS,
    STUDY_DIR,
    CDPBrowser,
    ServerHarness,
    TestCaseSpec,
    WSClient,
    _check,
    _check_close,
    _check_finite,
    get_world_snapshot,
    http_get_json,
    import_study_module,
    managed_temp_dir,
    pinned_env,
    sha256_file,
    step_coupled,
    strip_wall_clock_fields,
    validate_brain_snapshot,
    validate_dish_snapshot,
)
from tier1_features import ALL_RUNGS


def t4_01_closed_loop_foraging_survival(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    wmod = import_study_module("d414_world")

    closed_viabs: list[float] = []
    null_viabs: list[float] = []
    for seed in E2E_SEEDS[:3]:
        w_c = wmod.PetriDishWorld(seed=seed)
        a_c = eng.UnifiedResonantAmoeba(seed=seed)
        w_n = wmod.PetriDishWorld(seed=seed)
        a_n = a_c.clone(seed)
        w_n.set_manifold_mode("wrong")
        a_n.intervene("manifold_mode", "wrong")
        a_n.intervene("wc_zero", True)

        for _ in range(60):
            r_c = step_coupled(w_c, a_c)
            r_n = step_coupled(w_n, a_n)
            _check_finite(r_c["world"]["viability"], "closed-loop viability")
            _check_finite(r_n["world"]["viability"], "ablated-baseline viability")
            _check(
                r_n["brain"]["telemetry"]["interventions"].get("manifold_mode") == "wrong"
                and r_n["world"]["manifold_mode"] == "wrong",
                "Wrong manifold intervention reverted during T4-01",
            )

        vc = float(get_world_snapshot(w_c)["viability"])
        vn = float(get_world_snapshot(w_n)["viability"])
        _check(vc > 0.0, f"Closed-loop amoeba died (viability={vc}) on seed {seed}")
        closed_viabs.append(vc)
        null_viabs.append(vn)

    _check(
        float(np.mean(closed_viabs)) >= float(np.mean(null_viabs)) - 1e-6,
        f"Closed-loop mean viability ({np.mean(closed_viabs):.4f}) underperformed ablated baseline ({np.mean(null_viabs):.4f})",
    )


def t4_02_nutrient_to_toxin_revaluation_redirection(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    wmod = import_study_module("d414_world")
    world = wmod.PetriDishWorld(seed=E2E_SEEDS[5])
    amoeba = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[5])

    for _ in range(30):
        step_coupled(world, amoeba)
    snap_mid = get_world_snapshot(world)
    nut = min(
        [e for e in snap_mid["entities"] if e["kind"] == "nutrient"],
        key=lambda e: math.hypot(float(e["x"]) - float(snap_mid["x"]), float(e["y"]) - float(snap_mid["y"])),
    )
    world.flip_entity(nut["id"])
    flipped_ent = next(e for e in get_world_snapshot(world)["entities"] if e["id"] == nut["id"])
    _check(flipped_ent["kind"] == "toxin", "Entity failed to flip to toxin")

    feeler_frames = 0
    for _ in range(45):
        res = step_coupled(world, amoeba)
        if res["world"]["feelers"]:
            feeler_frames += 1
        validate_dish_snapshot(res["world"])
        validate_brain_snapshot(res["brain"])
    _check(feeler_frames > 0, "Expected projective feelers during revaluation phase")
    final_dish = get_world_snapshot(world)
    _check(float(final_dish["viability"]) > 0.0, "Amoeba failed to maintain positive viability after nutrient->toxin flip")


def t4_03_dynamic_distractor_and_obstacle_avoidance(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    wmod = import_study_module("d414_world")
    world = wmod.PetriDishWorld(seed=E2E_SEEDS[6])
    amoeba = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[6])

    for _ in range(15):
        step_coupled(world, amoeba)
    snap0 = get_world_snapshot(world)
    g0 = next(e for e in snap0["entities"] if e["kind"] == "goal")
    ax, ay = float(snap0["x"]), float(snap0["y"])
    gx, gy = float(g0["x"]), float(g0["y"])
    for frac in (0.3, 0.5, 0.7):
        world.drop_distractor(ax + (gx - ax) * frac, ay + (gy - ay) * frac)

    wc_norms: list[float] = []
    for _ in range(45):
        res = step_coupled(world, amoeba)
        wc_norms.append(float(res["brain"]["telemetry"]["wc_norm"]))
        validate_dish_snapshot(res["world"])
    _check(max(wc_norms) > 0.0, "Working-context latch collapsed during distractor injection")


def t4_04_causal_falsifier_ablation_and_recovery_cycle(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    wmod = import_study_module("d414_world")
    world = wmod.PetriDishWorld(seed=E2E_SEEDS[7])
    amoeba = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[7])

    # Baseline
    for _ in range(20):
        base = step_coupled(world, amoeba)
    _check(float(base["brain"]["telemetry"]["wc_norm"]) >= 0.0, "Invalid baseline wc_norm")

    # 1) wc_zero ablation -> restore
    amoeba.intervene("wc_zero", True)
    for _ in range(15):
        r_wc = step_coupled(world, amoeba)
    _check_close(r_wc["brain"]["telemetry"]["wc_norm"], 0.0, atol=1e-9, msg="wc_zero did not collapse wc_norm")
    amoeba.intervene("wc_zero", False)
    for _ in range(15):
        r_wc_rec = step_coupled(world, amoeba)
    _check(r_wc_rec["brain"]["telemetry"]["interventions"].get("wc_zero") is False, "wc_zero restore failed")

    # 2) wrong manifold -> restore
    world.set_manifold_mode("wrong")
    amoeba.intervene("manifold_mode", "wrong")
    for _ in range(15):
        r_man = step_coupled(world, amoeba)
    _check(r_man["brain"]["telemetry"]["interventions"].get("manifold_mode") == "wrong", "wrong manifold failed")
    _check(r_man["world"]["manifold_mode"] == "wrong", "world wrong manifold failed")
    world.set_manifold_mode("matched")
    amoeba.intervene("manifold_mode", "matched")
    for _ in range(15):
        r_man_rec = step_coupled(world, amoeba)
    _check(r_man_rec["brain"]["telemetry"]["interventions"].get("manifold_mode") == "matched", "manifold restore failed")
    _check(r_man_rec["world"]["manifold_mode"] == "matched", "world manifold restore failed")

    # 3) elig_zero -> restore
    amoeba.intervene("elig_zero", True)
    for _ in range(15):
        r_el = step_coupled(world, amoeba)
    _check_close(r_el["brain"]["telemetry"]["elig_norm"], 0.0, atol=1e-9, msg="elig_zero did not collapse elig_norm")
    amoeba.intervene("elig_zero", False)
    for _ in range(15):
        r_el_rec = step_coupled(world, amoeba)
    _check(r_el_rec["brain"]["telemetry"]["interventions"].get("elig_zero") is False, "elig_zero restore failed")
    validate_brain_snapshot(r_el_rec["brain"])


def t4_05_headless_stage2_confirmatory_audit_flow(ctx: dict[str, Any]) -> None:
    with managed_temp_dir(prefix="d414_t4_audit_") as tmp:
        dis_out = tmp / "disjoint.json"
        p_dis = subprocess.run(
            [sys.executable, str(STUDY_DIR / "check_seed_disjointness.py"), "--out", str(dis_out)],
            cwd=str(STUDY_DIR),
            env=pinned_env(),
            capture_output=True,
            text=True,
            timeout=60,
        )
        _check(p_dis.returncode == 0 and dis_out.is_file(), f"Seed disjointness CLI failed: {p_dis.stderr}")

        lock_sha = sha256_file(STUDY_DIR / "PREREG_LOCK.json")
        conf = json.loads((STUDY_DIR / "artifacts" / "confirmatory_results.json").read_text(encoding="utf-8"))
        _check(conf.get("prereg_lock_sha256") == lock_sha, "Confirmatory artifact prereg_lock_sha256 mismatch")

        py_out = tmp / "py.json"
        pyo_out = tmp / "pyo.json"
        cmd = [str(STUDY_DIR / "run_d414.py"), "--seeds", str(E2E_SEEDS[0]), str(E2E_SEEDS[1]), "--workers", "1", "--out"]
        r1 = subprocess.run([sys.executable, *cmd, str(py_out)], cwd=str(STUDY_DIR), env=pinned_env({"PYTHONDONTWRITEBYTECODE": "1"}), capture_output=True, text=True, timeout=180)
        r2 = subprocess.run([sys.executable, "-O", *cmd, str(pyo_out)], cwd=str(STUDY_DIR), env=pinned_env({"PYTHONDONTWRITEBYTECODE": "1"}), capture_output=True, text=True, timeout=180)
        _check(r1.returncode == r2.returncode, f"py vs pyO returncode mismatch: {r1.returncode} vs {r2.returncode}")
        _check(py_out.is_file() and pyo_out.is_file(), "Missing py/pyO subset output files")
        j1 = strip_wall_clock_fields(json.loads(py_out.read_text(encoding="utf-8")))
        j2 = strip_wall_clock_fields(json.loads(pyo_out.read_text(encoding="utf-8")))
        _check(json.dumps(j1, sort_keys=True) == json.dumps(j2, sort_keys=True), "py vs pyO subset JSON mismatch")

        report = (STUDY_DIR / "REPORT.md").read_text(encoding="utf-8")
        for rung in ALL_RUNGS:
            _check(rung in report, f"REPORT.md missing {rung}")


def t4_06_full_chrome158_webgl2_cdp_observatory_session(ctx: dict[str, Any]) -> None:
    ss_dir_raw = ctx.get("screenshots_dir")
    ss_dir = Path(ss_dir_raw) if ss_dir_raw else None

    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser(width=1600, height=960) as br:
        br.navigate(srv.base_url)
        canvases = br.discover_canvases()
        c2d = [c for c in canvases if c["has2d"] and not c["hasGL2"]]
        c3d = [c for c in canvases if c["hasGL2"] and not c["has2d"]]
        _check(len(c2d) >= 1 and len(c3d) >= 1, f"Expected both 2D and WebGL2 canvases, got {canvases}")

        metrics = br.get_layout_metrics()
        rgb0 = br.capture_rgb(save_path=(ss_dir / "t4_06_initial.png") if ss_dir else None)
        crop2d_0 = br.crop_canvas(rgb0, c2d[0], metrics)
        crop3d_0 = br.crop_canvas(rgb0, c3d[0], metrics)
        _check(float(crop2d_0.std()) > 2.0 and float(crop3d_0.std()) > 2.0, "Initial 2D or 3D canvas blank")

        txt0 = br.read_body_text()
        time.sleep(0.7)
        rgb1 = br.capture_rgb()
        txt1 = br.read_body_text()
        _check(txt0 != txt1, "Telemetry DOM text did not update during live observatory run")
        _check(int(np.count_nonzero(np.any(br.crop_canvas(rgb1, c2d[0], metrics) != crop2d_0, axis=-1))) > 20, "2D canvas static")
        _check(int(np.count_nonzero(np.any(br.crop_canvas(rgb1, c3d[0], metrics) != crop3d_0, axis=-1))) > 20, "3D canvas static")

        # Dish click moves goal
        _, _, s_before_click = http_get_json(f"{srv.base_url}/api/snapshot")
        g_before = next(e for e in s_before_click["dish"]["entities"] if e["kind"] == "goal")
        r2d = c2d[0]["rect"]
        fx = 0.22 if float(g_before["x"]) >= 0 else 0.78
        fy = 0.22 if float(g_before["y"]) >= 0 else 0.78
        br.click_point(r2d["left"] + r2d["width"] * fx, r2d["top"] + r2d["height"] * fy)
        time.sleep(0.25)
        _, _, s_after_click = http_get_json(f"{srv.base_url}/api/snapshot")
        g_after = next(e for e in s_after_click["dish"]["entities"] if e["kind"] == "goal")
        _check(math.hypot(float(g_after["x"]) - float(g_before["x"]), float(g_after["y"]) - float(g_before["y"])) > 0.05, "Dish click did not move goal")

        # Exercise all 6 causal falsifiers via accessible UI controls
        br.click_control("move_goal")
        br.click_control("flip_entity")
        br.click_control("drop_distractor")
        br.click_control("wc_ablation")
        br.click_control("manifold_swap")
        br.click_control("elig_ablation")
        time.sleep(0.35)
        _, _, s_fals = http_get_json(f"{srv.base_url}/api/snapshot")
        iv = s_fals["telemetry"]["interventions"]
        _check(iv.get("wc_zero") is True and iv.get("elig_zero") is True and iv.get("manifold_mode") == "wrong", f"Falsifiers failed in full session: {iv}")
        if ss_dir:
            br.capture_rgb(save_path=ss_dir / "t4_06_falsifiers_active.png")

        # Transport controls: pause -> step -> speed -> resume -> reset
        br.click_control("pause")
        _, _, s_p = http_get_json(f"{srv.base_url}/api/snapshot")
        br.click_control("step")
        _, _, s_st = http_get_json(f"{srv.base_url}/api/snapshot")
        _check(int(s_st["telemetry"]["step"]) > int(s_p["telemetry"]["step"]), "Step failed during T4-06")
        br.set_speed_control(5.0)
        br.click_control("resume")
        time.sleep(0.4)
        br.click_control("reset")
        time.sleep(0.3)
        if ss_dir:
            br.capture_rgb(save_path=ss_dir / "t4_06_after_reset.png")

        br.assert_clean_session()


def t4_07_extended_stress_and_clean_teardown(ctx: dict[str, Any]) -> None:
    srv = ServerHarness(seed=E2E_SEEDS[0])
    with srv:
        with CDPBrowser(width=1440, height=900) as br:
            br.navigate(srv.base_url)
            _, max_spd = br.get_speed_bounds()
            for spd in (1.0, min(5.0, max_spd), min(8.0, max_spd), 1.0):
                br.set_speed_control(spd, settle_s=0.3)
            br.click_control("pause")
            for _ in range(5):
                br.click_control("step", settle_s=0.1)
            with WSClient(srv.ws_url) as ws:
                ws.send_cmd({"cmd": "reset", "seed": E2E_SEEDS[4]})
                ws.send_cmd({"cmd": "resume"})
            time.sleep(1.5)
            _, _, snap = http_get_json(f"{srv.base_url}/api/snapshot")
            validate_dish_snapshot(snap["dish"])
            validate_brain_snapshot({**snap["brain"], "telemetry": snap["telemetry"]})
            br.assert_clean_session()
    _check(srv.proc is not None and srv.proc.poll() is not None, "Server did not terminate cleanly on SIGTERM")


def get_tier4_specs() -> list[TestCaseSpec]:
    return [
        TestCaseSpec("T4-01", 4, "F1,F2", "Closed-Loop Foraging & Metabolic Viability Survival", ("M1",), False, t4_01_closed_loop_foraging_survival),
        TestCaseSpec("T4-02", 4, "F1,F2", "Nutrient<->Toxin Revaluation & Behavioral Redirection", ("M1",), False, t4_02_nutrient_to_toxin_revaluation_redirection),
        TestCaseSpec("T4-03", 4, "F1,F2", "Dynamic Distractor & Obstacle Avoidance", ("M1",), False, t4_03_dynamic_distractor_and_obstacle_avoidance),
        TestCaseSpec("T4-04", 4, "F1,F2,F3", "Causal Falsifier Ablation-Then-Recovery Cycle", ("M1",), False, t4_04_causal_falsifier_ablation_and_recovery_cycle),
        TestCaseSpec("T4-05", 4, "F1,F3,F4", "End-to-End Headless Stage 2 Confirmatory Audit Flow", ("M1", "M2"), False, t4_05_headless_stage2_confirmatory_audit_flow),
        TestCaseSpec("T4-06", 4, "F5,F6,F7,F8", "Full Chrome 158 Headless WebGL2 + CDP Observatory Session", ("M1", "M3"), True, t4_06_full_chrome158_webgl2_cdp_observatory_session),
        TestCaseSpec("T4-07", 4, "F5,F6,F7,F8", "Extended Interactive Stress & Clean Lifecycle Teardown", ("M1", "M3"), True, t4_07_extended_stress_and_clean_teardown),
    ]

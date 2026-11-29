"""Tier 3: Cross-feature pairwise integration tests (16 tests: T3-01..T3-16)."""

from __future__ import annotations

import json
import math
import subprocess
import sys
import time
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
    get_dish_amoeba,
    get_world_observation,
    get_world_snapshot,
    http_get_json,
    import_study_module,
    managed_temp_dir,
    pinned_env,
    sha256_file,
    step_coupled,
    validate_brain_snapshot,
    validate_dish_snapshot,
)
from tier1_features import ALL_RUNGS, _invoke_rung_evaluator


def t3_01_f1_f2_move_goal_wrong_manifold(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    wmod = import_study_module("d414_world")
    base_org = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[0])

    def _run(mode: str) -> tuple[float, float]:
        world = wmod.PetriDishWorld(seed=E2E_SEEDS[0])
        amoeba = base_org.clone(E2E_SEEDS[0])
        world.move_goal(-0.75, 0.70)
        world.set_manifold_mode(mode)
        amoeba.intervene("manifold_mode", mode)
        scores: list[float] = []
        for _ in range(40):
            res = step_coupled(world, amoeba)
            _check(
                res["brain"]["telemetry"]["interventions"].get("manifold_mode") == mode,
                f"Manifold mode reverted unexpectedly during {mode!r} run",
            )
            scores.append(float(res["brain"]["telemetry"]["plan_success_rate"]))
        world.set_manifold_mode("matched")
        amoeba.intervene("manifold_mode", "matched")
        res_rec = step_coupled(world, amoeba)
        _check(res_rec["brain"]["telemetry"]["interventions"].get("manifold_mode") == "matched", "Failed to restore matched manifold")
        return float(np.mean(scores)), float(scores[-1])

    matched_mean, _ = _run("matched")
    wrong_mean, _ = _run("wrong")
    _check_finite(matched_mean, "matched plan_success_rate")
    _check_finite(wrong_mean, "wrong plan_success_rate")
    _check(matched_mean >= wrong_mean - 1e-6, f"Matched manifold ({matched_mean:.4f}) unexpectedly worse than wrong ({wrong_mean:.4f})")


def t3_02_f1_f2_flip_nutrient_toxin_zero_elig(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    wmod = import_study_module("d414_world")
    base_org = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[1])

    def _run_flipped(elig_zero: bool) -> dict[str, Any]:
        world = wmod.PetriDishWorld(seed=E2E_SEEDS[1])
        amoeba = base_org.clone(E2E_SEEDS[1])
        for _ in range(15):
            step_coupled(world, amoeba)
        snap0 = get_world_snapshot(world)
        nut = next(e for e in snap0["entities"] if e["kind"] == "nutrient")
        if elig_zero:
            amoeba.intervene("elig_zero", True)
        world.flip_entity(nut["id"])
        for _ in range(30):
            last = step_coupled(world, amoeba)
        return last

    intact_last = _run_flipped(False)
    ablated_last = _run_flipped(True)
    validate_brain_snapshot(intact_last["brain"])
    validate_brain_snapshot(ablated_last["brain"])
    _check_close(ablated_last["brain"]["telemetry"]["elig_norm"], 0.0, atol=1e-9, msg="elig_zero failed to clamp elig_norm")
    _check(intact_last["brain"]["telemetry"]["elig_norm"] >= ablated_last["brain"]["telemetry"]["elig_norm"], "Intact elig_norm < ablated")


def t3_03_f1_f2_drop_distractor_zero_wc(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    wmod = import_study_module("d414_world")
    base_org = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[2])

    w_ok = wmod.PetriDishWorld(seed=E2E_SEEDS[2])
    a_ok = base_org.clone(E2E_SEEDS[2])
    w_ab = wmod.PetriDishWorld(seed=E2E_SEEDS[2])
    a_ab = base_org.clone(E2E_SEEDS[2])
    a_ab.intervene("wc_zero", True)

    for k in range(30):
        if k == 8:
            w_ok.drop_distractor(0.2, 0.2)
            w_ab.drop_distractor(0.2, 0.2)
        r_ok = step_coupled(w_ok, a_ok)
        r_ab = step_coupled(w_ab, a_ab)
    _check(float(r_ok["brain"]["telemetry"]["wc_norm"]) > 0.0, "Intact wc_norm collapsed unexpectedly")
    _check_close(float(r_ab["brain"]["telemetry"]["wc_norm"]), 0.0, atol=1e-9, msg="wc_zero did not collapse wc_norm")


def t3_04_f1_f2_think_vs_act_and_displacement(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    wmod = import_study_module("d414_world")
    world = wmod.PetriDishWorld(seed=E2E_SEEDS[3])
    amoeba = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[3])
    d0 = get_world_snapshot(world)
    x0, y0 = float(d0["x"]), float(d0["y"])
    max_dist = 0.0
    feeler_frames = 0
    modes_seen: set[str] = set()
    last_tel: dict[str, Any] = {}
    for _ in range(50):
        res = step_coupled(world, amoeba)
        d = res["world"]
        tel = res["brain"]["telemetry"]
        last_tel = tel
        modes_seen.add(str(d["mode"]))
        if d["feelers"]:
            feeler_frames += 1
        max_dist = max(max_dist, math.hypot(float(d["x"]) - x0, float(d["y"]) - y0))
    _check(feeler_frames > 0, "No feelers observed across coupled steps")
    _check("think" in modes_seen and "act" in modes_seen, f"Expected both think and act modes, saw {modes_seen}")
    tc = float(last_tel["think_cost"])
    ac = float(last_tel["act_cost"])
    _check(0.0 < tc < ac, f"Expected 0.0 < think_cost < act_cost, got think_cost={tc}, act_cost={ac}")
    _check(max_dist > 1e-3, f"Amoeba exhibited zero displacement ({max_dist})")


def t3_05_f1_f3_preregistered_tasks_run_on_engine(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    wmod = import_study_module("d414_world")
    tasks_mod = import_study_module("d414_tasks")
    amoeba = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[1])
    for rung in ALL_RUNGS:
        rung_res = _invoke_rung_evaluator(tasks_mod, rung, amoeba, E2E_SEEDS[1])
        _check(isinstance(rung_res, dict) and len(rung_res) > 0, f"Empty rung result for {rung}")
        for k, v in rung_res.items():
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                _check_finite(v, f"{rung}.{k}")

    world = wmod.PetriDishWorld(seed=E2E_SEEDS[1])
    for _ in range(5):
        obs = world.observe()
        inv = tasks_mod.verify_non_linguistic_invariant(obs)
        _check(inv["language_channel_count"] == 0, "World observation leaked language channels")
        dec = amoeba.step(obs)
        cons = world.apply_action(dec)
        amoeba.observe_consequence(cons)
        validate_brain_snapshot(amoeba.get_brain_snapshot())


def t3_06_f3_f4_prereg_lock_and_confirmatory_parity(ctx: dict[str, Any]) -> None:
    lock = json.loads((STUDY_DIR / "PREREG_LOCK.json").read_text(encoding="utf-8"))
    lock_sha = sha256_file(STUDY_DIR / "PREREG_LOCK.json")
    conf = json.loads((STUDY_DIR / "artifacts" / "confirmatory_results.json").read_text(encoding="utf-8"))
    _check(
        conf.get("prereg_lock_sha256") == lock_sha,
        f"prereg_lock_sha256 mismatch: conf={conf.get('prereg_lock_sha256')} vs actual={lock_sha}",
    )
    for k, val in lock.items():
        if "sha256" in k.lower() and isinstance(val, dict):
            for rel, h in val.items():
                p = STUDY_DIR / rel
                if p.is_file() and isinstance(h, str) and len(h) == 64:
                    _check(sha256_file(p) == h, f"Locked file {rel} SHA256 mismatch")


def t3_07_f1_f5_headless_vs_live_ws_parity(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    wmod = import_study_module("d414_world")
    seed = E2E_SEEDS[2]

    with ServerHarness(seed=seed) as srv:
        with WSClient(srv.ws_url) as ws:
            ws.send_cmd({"cmd": "pause"})
            s_paused = ws.drain_latest_snapshot(timeout=0.5, settle_s=0.2)
            paused_step = int(s_paused["telemetry"]["step"])
            ws.send_cmd({"cmd": "step", "n": 10})
            s_after = ws.recv_until_step_at_least(paused_step + 10, timeout=4.0)
            target_step = int(s_after["telemetry"]["step"])

        _, _, srv_snap = http_get_json(f"{srv.base_url}/api/snapshot")

    # Run headless for exact same total step count if session class exists or world+engine pair
    sess_cls = getattr(wmod, "AmoebaObservatorySession", None)
    if sess_cls is not None:
        sess = sess_cls(seed=seed)
        for _ in range(target_step):
            sess.step()
        head_snap = sess.snapshot()
    else:
        world = wmod.PetriDishWorld(seed=seed)
        amoeba = eng.UnifiedResonantAmoeba(seed=seed)
        for _ in range(target_step):
            step_coupled(world, amoeba)
        head_snap = {
            "dish": get_world_snapshot(world),
            "brain": amoeba.get_brain_snapshot(),
            "telemetry": amoeba.get_brain_snapshot()["telemetry"],
        }

    _check(int(head_snap["telemetry"]["step"]) == int(srv_snap["telemetry"]["step"]), "Step parity mismatch")
    head_am = get_dish_amoeba(head_snap["dish"])
    srv_am = get_dish_amoeba(srv_snap["dish"])
    _check_close(head_am["x"], srv_am["x"], rtol=1e-9, atol=1e-9, msg="Dish x parity mismatch")
    _check_close(head_am["y"], srv_am["y"], rtol=1e-9, atol=1e-9, msg="Dish y parity mismatch")
    _check_close(head_snap["telemetry"]["coherence"], srv_snap["telemetry"]["coherence"], rtol=1e-9, atol=1e-9, msg="Coherence parity mismatch")
    _check_close(head_snap["telemetry"]["energy"], srv_snap["telemetry"]["energy"], rtol=1e-9, atol=1e-9, msg="Energy parity mismatch")


def t3_08_f2_f5_ws_world_mutations_update_snapshot(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv:
        with WSClient(srv.ws_url) as ws:
            ws.send_cmd({"cmd": "pause"})
            time.sleep(0.15)
            _, _, s0 = http_get_json(f"{srv.base_url}/api/snapshot")
            nut = next(e for e in s0["dish"]["entities"] if e["kind"] == "nutrient")
            ws.send_cmd({"cmd": "move_goal", "x": 0.66, "y": -0.58})
            ws.send_cmd({"cmd": "flip_entity", "id": nut["id"]})
            ws.send_cmd({"cmd": "drop_distractor", "x": -0.2, "y": -0.2})
            time.sleep(0.25)
            _, _, s1 = http_get_json(f"{srv.base_url}/api/snapshot")
            g = next(e for e in s1["dish"]["entities"] if e["kind"] == "goal")
            _check_close(g["x"], 0.66, atol=0.15, msg="WS move_goal x mismatch")
            _check_close(g["y"], -0.58, atol=0.15, msg="WS move_goal y mismatch")
            f_ent = next(e for e in s1["dish"]["entities"] if e["id"] == nut["id"])
            _check(f_ent["kind"] == "toxin", "WS flip_entity mismatch")
            _check(any(e["kind"] == "distractor" for e in s1["dish"]["entities"]), "WS drop_distractor missing")


def t3_09_f5_f6_ws_and_2d_canvas_round_trip(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        _, _, s0 = http_get_json(f"{srv.base_url}/api/snapshot")
        g0 = next(e for e in s0["dish"]["entities"] if e["kind"] == "goal")
        c2d = [c for c in br.discover_canvases() if c["has2d"] and not c["hasGL2"]][0]
        metrics = br.get_layout_metrics()
        crop0 = br.crop_canvas(br.capture_rgb(), c2d, metrics)
        r = c2d["rect"]
        fx = 0.2 if float(g0["x"]) >= 0 else 0.8
        fy = 0.2 if float(g0["y"]) >= 0 else 0.8
        br.click_point(r["left"] + r["width"] * fx, r["top"] + r["height"] * fy)
        time.sleep(0.35)
        _, _, s1 = http_get_json(f"{srv.base_url}/api/snapshot")
        g1 = next(e for e in s1["dish"]["entities"] if e["kind"] == "goal")
        _check(math.hypot(float(g1["x"]) - float(g0["x"]), float(g1["y"]) - float(g0["y"])) > 0.05, "2D canvas click did not move goal")
        crop1 = br.crop_canvas(br.capture_rgb(), c2d, metrics)
        _check(int(np.count_nonzero(np.any(crop1 != crop0, axis=-1))) > 15, "2D canvas pixels unchanged after click")
        br.assert_clean_session()


def t3_10_f5_f7_ws_step_updates_3d_brain_canvas(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        with WSClient(srv.ws_url) as ws:
            ws.send_cmd({"cmd": "pause"})
            time.sleep(0.2)
            c3d = [c for c in br.discover_canvases() if c["hasGL2"] and not c["has2d"]][0]
            metrics = br.get_layout_metrics()
            crop0 = br.crop_canvas(br.capture_rgb(), c3d, metrics)
            ws.send_cmd({"cmd": "step", "n": 20})
            time.sleep(0.35)
            crop1 = br.crop_canvas(br.capture_rgb(), c3d, metrics)
            _check(int(np.count_nonzero(np.any(crop1 != crop0, axis=-1))) > 15, "3D brain canvas did not update after WS step(20)")
        br.assert_clean_session()


def t3_11_f6_f7_dual_view_feelers_and_constellations(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        canvases = br.discover_canvases()
        c2d = [c for c in canvases if c["has2d"] and not c["hasGL2"]][0]
        c3d = [c for c in canvases if c["hasGL2"] and not c["has2d"]][0]
        metrics = br.get_layout_metrics()
        rgb0 = br.capture_rgb()
        with WSClient(srv.ws_url) as ws:
            ws.send_cmd({"cmd": "move_goal", "x": -0.75, "y": -0.75})
        time.sleep(0.5)
        rgb1 = br.capture_rgb()
        d2 = int(np.count_nonzero(np.any(br.crop_canvas(rgb1, c2d, metrics) != br.crop_canvas(rgb0, c2d, metrics), axis=-1)))
        d3 = int(np.count_nonzero(np.any(br.crop_canvas(rgb1, c3d, metrics) != br.crop_canvas(rgb0, c3d, metrics), axis=-1)))
        _check(d2 > 15 and d3 > 15, f"Dual-view sync deltas too small: 2D={d2}, 3D={d3}")
        br.assert_clean_session()


def t3_12_f6_f7_dual_view_wrong_manifold_effect(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        canvases = br.discover_canvases()
        c2d = [c for c in canvases if c["has2d"] and not c["hasGL2"]][0]
        c3d = [c for c in canvases if c["hasGL2"] and not c["has2d"]][0]
        metrics = br.get_layout_metrics()
        rgb0 = br.capture_rgb()
        with WSClient(srv.ws_url) as ws:
            ws.send_cmd({"cmd": "set_manifold_mode", "mode": "wrong"})
        time.sleep(0.5)
        _, _, snap = http_get_json(f"{srv.base_url}/api/snapshot")
        _check(snap["telemetry"]["interventions"].get("manifold_mode") == "wrong", "Manifold mode did not switch to wrong")
        rgb1 = br.capture_rgb()
        d2 = int(np.count_nonzero(np.any(br.crop_canvas(rgb1, c2d, metrics) != br.crop_canvas(rgb0, c2d, metrics), axis=-1)))
        d3 = int(np.count_nonzero(np.any(br.crop_canvas(rgb1, c3d, metrics) != br.crop_canvas(rgb0, c3d, metrics), axis=-1)))
        _check(d2 > 10 and d3 > 10, f"Dual-view manifold swap deltas too small: 2D={d2}, 3D={d3}")
        br.assert_clean_session()


def t3_13_f5_f8_ui_falsifier_toggles_drive_backend(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        br.click_control("wc_ablation")
        br.click_control("manifold_swap")
        br.click_control("elig_ablation")
        time.sleep(0.3)
        _, _, snap = http_get_json(f"{srv.base_url}/api/snapshot")
        iv = snap["telemetry"]["interventions"]
        _check(iv.get("wc_zero") is True and iv.get("elig_zero") is True and iv.get("manifold_mode") == "wrong", f"Backend interventions mismatch: {iv}")
        br.assert_clean_session()


def t3_14_f8_f6_ui_distractor_and_flip_update_dish(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        _, _, s0 = http_get_json(f"{srv.base_url}/api/snapshot")
        dist_pos0 = [(round(float(e["x"]), 4), round(float(e["y"]), 4)) for e in s0["dish"]["entities"] if e["kind"] == "distractor"]
        d0 = len(dist_pos0)
        kinds0 = {e["id"]: e["kind"] for e in s0["dish"]["entities"]}
        c2d = [c for c in br.discover_canvases() if c["has2d"] and not c["hasGL2"]][0]
        metrics = br.get_layout_metrics()
        crop0 = br.crop_canvas(br.capture_rgb(), c2d, metrics)

        br.click_control("drop_distractor")
        br.click_control("flip_entity")
        time.sleep(0.35)

        _, _, s1 = http_get_json(f"{srv.base_url}/api/snapshot")
        dist_pos1 = [(round(float(e["x"]), 4), round(float(e["y"]), 4)) for e in s1["dish"]["entities"] if e["kind"] == "distractor"]
        d1 = len(dist_pos1)
        flipped = [e for e in s1["dish"]["entities"] if e["id"] in kinds0 and e["kind"] != kinds0[e["id"]]]
        _check(d1 >= 1 and (d1 > d0 or dist_pos1 != dist_pos0), "UI Drop Distractor did not add or relocate distractor")
        _check(len(flipped) >= 1, "UI Flip button did not flip entity polarity")
        crop1 = br.crop_canvas(br.capture_rgb(), c2d, metrics)
        _check(int(np.count_nonzero(np.any(crop1 != crop0, axis=-1))) > 15, "2D dish canvas unchanged after distractor/flip")
        br.assert_clean_session()


def t3_15_f8_f7_ui_transport_synced_with_3d_brain(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        c3d = [c for c in br.discover_canvases() if c["hasGL2"] and not c["has2d"]][0]
        metrics = br.get_layout_metrics()
        br.click_control("pause")
        _, _, s_p = http_get_json(f"{srv.base_url}/api/snapshot")
        step_p = int(s_p["telemetry"]["step"])
        crop_p = br.crop_canvas(br.capture_rgb(), c3d, metrics)
        for _ in range(5):
            br.click_control("step", settle_s=0.1)
        _, _, s_s = http_get_json(f"{srv.base_url}/api/snapshot")
        _check(int(s_s["telemetry"]["step"]) >= step_p + 5, "Step buttons did not increment step")
        crop_s = br.crop_canvas(br.capture_rgb(), c3d, metrics)
        _check(int(np.count_nonzero(np.any(crop_s != crop_p, axis=-1))) > 10, "3D brain did not update across UI steps")
        br.click_control("reset")
        time.sleep(0.25)
        _, _, s_r = http_get_json(f"{srv.base_url}/api/snapshot")
        _check(int(s_r["telemetry"]["step"]) < int(s_s["telemetry"]["step"]), "Reset did not reset step")
        br.assert_clean_session()


def t3_16_f1_f4_f5_single_thread_pinning_headless_and_live(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv:
        st, _, h = http_get_json(f"{srv.base_url}/api/health")
        _check(st == 200 and h.get("status") == "ok", "Server unhealthy under pinned single-thread env")
    with managed_temp_dir(prefix="d414_t3_16_") as tmp:
        out_p = tmp / "sub.json"
        proc = subprocess.run(
            [sys.executable, str(STUDY_DIR / "run_d414.py"), "--seeds", str(E2E_SEEDS[0]), "--workers", "1", "--out", str(out_p)],
            cwd=str(STUDY_DIR),
            env=pinned_env(),
            capture_output=True,
            text=True,
            timeout=120,
        )
        _check(out_p.is_file(), f"run_d414.py failed under single-thread env (rc={proc.returncode}): {proc.stderr}")


def get_tier3_specs() -> list[TestCaseSpec]:
    return [
        TestCaseSpec("T3-01", 3, "F1xF2", "Move Goal + Wrong Manifold Geometry", ("M1",), False, t3_01_f1_f2_move_goal_wrong_manifold),
        TestCaseSpec("T3-02", 3, "F1xF2", "Flip Nutrient<->Toxin + Zero Eligibility", ("M1",), False, t3_02_f1_f2_flip_nutrient_toxin_zero_elig),
        TestCaseSpec("T3-03", 3, "F1xF2", "Drop Distractor + Zero Working Context", ("M1",), False, t3_03_f1_f2_drop_distractor_zero_wc),
        TestCaseSpec("T3-04", 3, "F1xF2", "Think/Wait Viability vs Feelers & Pseudopod Act", ("M1",), False, t3_04_f1_f2_think_vs_act_and_displacement),
        TestCaseSpec("T3-05", 3, "F1xF3", "Preregistered d414_tasks Rungs Execute on Engine", ("M1",), False, t3_05_f1_f3_preregistered_tasks_run_on_engine),
        TestCaseSpec("T3-06", 3, "F3xF4", "Disjoint Seed Lock + Confirmatory Runner Parity", ("M1", "M2"), False, t3_06_f3_f4_prereg_lock_and_confirmatory_parity),
        TestCaseSpec("T3-07", 3, "F1xF5", "Headless Engine == Live /ws Snapshot Parity", ("M1", "M3"), False, t3_07_f1_f5_headless_vs_live_ws_parity),
        TestCaseSpec("T3-08", 3, "F2xF5", "World Mutations Over /ws Update /api/snapshot", ("M1", "M3"), False, t3_08_f2_f5_ws_world_mutations_update_snapshot),
        TestCaseSpec("T3-09", 3, "F5xF6", "/ws Stream -> 2D Canvas + Dish Click Round-Trip", ("M1", "M3"), True, t3_09_f5_f6_ws_and_2d_canvas_round_trip),
        TestCaseSpec("T3-10", 3, "F5xF7", "/ws Brain Snapshot -> 3D Three.js Field Update", ("M1", "M3"), True, t3_10_f5_f7_ws_step_updates_3d_brain_canvas),
        TestCaseSpec("T3-11", 3, "F6xF7", "Dual-View Sync: Think Feelers + 3D Constellations", ("M1", "M3"), True, t3_11_f6_f7_dual_view_feelers_and_constellations),
        TestCaseSpec("T3-12", 3, "F6xF7", "Dual-View Wrong Manifold Effect", ("M1", "M3"), True, t3_12_f6_f7_dual_view_wrong_manifold_effect),
        TestCaseSpec("T3-13", 3, "F5xF8", "UI Causal Falsifier Buttons Drive Backend State", ("M1", "M3"), True, t3_13_f5_f8_ui_falsifier_toggles_drive_backend),
        TestCaseSpec("T3-14", 3, "F8xF6", "UI Drop Distractor & Flip Buttons Update Dish", ("M1", "M3"), True, t3_14_f8_f6_ui_distractor_and_flip_update_dish),
        TestCaseSpec("T3-15", 3, "F8xF7", "UI Pause / Step / Reset Synced With 3D Brain", ("M1", "M3"), True, t3_15_f8_f7_ui_transport_synced_with_3d_brain),
        TestCaseSpec("T3-16", 3, "F1xF4xF5", "Single-Thread Pinning Across Headless & Live Server", ("M1", "M2", "M3"), False, t3_16_f1_f4_f5_single_thread_pinning_headless_and_live),
    ]

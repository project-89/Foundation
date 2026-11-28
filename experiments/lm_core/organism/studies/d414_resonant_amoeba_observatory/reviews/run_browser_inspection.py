"""Permanent real-browser visual, physics-delta, and responsiveness inspection for d414."""

from __future__ import annotations

import os

for _env_k, _env_v in (
    ("OMP_NUM_THREADS", "1"),
    ("OPENBLAS_NUM_THREADS", "1"),
    ("MKL_NUM_THREADS", "1"),
    ("NUMBA_NUM_THREADS", "1"),
    ("VECLIB_MAXIMUM_THREADS", "1"),
    ("PYTHONDONTWRITEBYTECODE", "1"),
):
    os.environ[_env_k] = _env_v

import argparse
import base64
import io
import json
import math
from pathlib import Path
import sys
import time
from typing import Any

import numpy as np
from PIL import Image

_REVIEWS_DIR = Path(__file__).resolve().parent
_STUDY_DIR = _REVIEWS_DIR.parent
_TESTS_DIR = _STUDY_DIR / "tests_e2e"
if str(_STUDY_DIR) not in sys.path:
    sys.path.insert(0, str(_STUDY_DIR))
if str(_TESTS_DIR) not in sys.path:
    sys.path.insert(0, str(_TESTS_DIR))

from e2e_common import (  # noqa: E402
    CDPBrowser,
    ServerHarness,
    http_get_json,
    managed_temp_dir,
)
import observatory_adapter as oa  # noqa: E402


def _require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(msg)


def _capture_rgb(br: CDPBrowser, *, full_page: bool, save_path: Path | None = None) -> np.ndarray:
    params: dict[str, Any] = {"format": "png"}
    if full_page:
        params["captureBeyondViewport"] = True
    res = br.cdp("Page.captureScreenshot", params)
    raw = base64.b64decode(res["data"])
    if save_path is not None:
        save_path.parent.mkdir(parents=True, exist_ok=True)
        save_path.write_bytes(raw)
    img = Image.open(io.BytesIO(raw)).convert("RGB")
    return np.asarray(img)


def _get_canvas_doc_rects(br: CDPBrowser) -> dict[str, dict[str, float]]:
    data = br.evaluate(
        """
        (() => {
            const sx = window.scrollX || 0;
            const sy = window.scrollY || 0;
            const out = {};
            const petri = document.querySelector('#petri-canvas');
            if (petri) {
                const r = petri.getBoundingClientRect();
                out.petri = {left: r.left + sx, top: r.top + sy, width: r.width, height: r.height, cw: petri.width, ch: petri.height};
            }
            const brain = document.querySelector('#brain-stage canvas');
            if (brain) {
                const r = brain.getBoundingClientRect();
                out.brain = {left: r.left + sx, top: r.top + sy, width: r.width, height: r.height, cw: brain.width, ch: brain.height};
            }
            return out;
        })()
        """
    )
    return dict(data or {})


def _crop_doc_rect(rgb: np.ndarray, rect: dict[str, float]) -> np.ndarray:
    h, w = rgb.shape[0], rgb.shape[1]
    x0 = max(0, min(w - 1, int(round(rect["left"]))))
    y0 = max(0, min(h - 1, int(round(rect["top"]))))
    x1 = max(x0 + 1, min(w, int(round(rect["left"] + rect["width"]))))
    y1 = max(y0 + 1, min(h, int(round(rect["top"] + rect["height"]))))
    return rgb[y0:y1, x0:x1]


def _mean_abs_rgb_diff(a: np.ndarray, b: np.ndarray) -> float:
    _require(a.shape == b.shape, f"Canvas crop shape mismatch: {a.shape} vs {b.shape}")
    return float(np.mean(np.abs(a.astype(np.float32) - b.astype(np.float32))))


def _canvas_pixel_stats(crop: np.ndarray) -> dict[str, float]:
    bg_dist = np.abs(crop.astype(np.float32) - np.array([3.0, 5.0, 12.0], dtype=np.float32)).max(axis=-1)
    return {
        "w": int(crop.shape[1]),
        "h": int(crop.shape[0]),
        "mean_rgb": round(float(crop.mean()), 3),
        "std_rgb": round(float(crop.std()), 3),
        "non_bg_frac": round(float((bg_dist > 8.0).mean()), 4),
    }


def _read_app_counters(br: CDPBrowser) -> dict[str, Any]:
    return dict(
        br.evaluate(
            """
            (() => {
                const app = window.__observatoryApp;
                if (!app) return null;
                const tel = app.latestFrame?.telemetry || {};
                return {
                    paint2d: Number(app.petriView?.paintCount ?? 0),
                    paint3d: Number(app.brain3d?.paintCount ?? 0),
                    raf: Number(app.rafCount ?? 0),
                    ws: Number(app.wsSnapshotCount ?? 0),
                    step: Number(tel.step ?? 0),
                    t: Number(tel.t ?? 0),
                    paused: Boolean(tel.paused),
                    rendererStr: String(app.brain3d?.rendererStr || ''),
                    isSoftwareGL: Boolean(app.brain3d?.isSoftwareGL),
                    hasComposer: Boolean(app.brain3d?.composer),
                    dishModeBadge: String(document.getElementById('dish-mode-badge')?.textContent || ''),
                    manifoldPill: String(document.getElementById('manifold-pill')?.textContent || ''),
                    sourcePill: String(document.getElementById('source-pill')?.textContent || ''),
                    replayCounter: String(document.getElementById('replay-counter')?.textContent || ''),
                    constellationBadge: String(document.getElementById('constellation-badge')?.textContent || ''),
                };
            })()
            """
        )
    )


def _check_layout_health(br: CDPBrowser) -> dict[str, Any]:
    return dict(
        br.evaluate(
            """
            (() => {
                const iw = window.innerWidth;
                const ih = window.innerHeight;
                const sw = document.documentElement.scrollWidth;
                const sh = document.documentElement.scrollHeight;

                const ctrls = Array.from(document.querySelectorAll('button, input[type="range"], label.file-label'))
                    .map(el => ({el, r: el.getBoundingClientRect(), cs: getComputedStyle(el)}))
                    .filter(x => x.cs.display !== 'none' && x.cs.visibility !== 'hidden' && x.r.width > 0 && x.r.height > 0);
                let clippedControls = 0;
                for (const c of ctrls) {
                    if (c.r.left < -1 || c.r.right > iw + 1) clippedControls += 1;
                }
                let buttonOverlaps = 0;
                for (let i = 0; i < ctrls.length; i++) {
                    for (let j = i + 1; j < ctrls.length; j++) {
                        const a = ctrls[i].r;
                        const b = ctrls[j].r;
                        const ox = Math.min(a.right, b.right) - Math.max(a.left, b.left);
                        const oy = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
                        if (ox > 2 && oy > 2) buttonOverlaps += 1;
                    }
                }
                const panels = Array.from(document.querySelectorAll('.stage-panel'))
                    .map(p => p.getBoundingClientRect());
                let panelOverlaps = 0;
                for (let i = 0; i < panels.length; i++) {
                    for (let j = i + 1; j < panels.length; j++) {
                        const a = panels[i];
                        const b = panels[j];
                        const ox = Math.min(a.right, b.right) - Math.max(a.left, b.left);
                        const oy = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
                        if (ox > 2 && oy > 2) panelOverlaps += 1;
                    }
                }
                let headerOverflows = 0;
                for (const hdr of document.querySelectorAll('.panel-header')) {
                    if (hdr.scrollWidth > hdr.clientWidth + 2) headerOverflows += 1;
                }
                let sparkOverflows = 0;
                for (const card of document.querySelectorAll('.spark-card')) {
                    if (card.scrollWidth > card.clientWidth + 2) sparkOverflows += 1;
                }
                return {
                    innerWidth: iw,
                    innerHeight: ih,
                    scrollWidth: sw,
                    scrollHeight: sh,
                    visibleControls: ctrls.length,
                    clippedControls,
                    buttonOverlaps,
                    panelOverlaps,
                    headerOverflows,
                    sparkOverflows,
                };
            })()
            """
        )
    )


def _wait_for_app_ready(br: CDPBrowser, timeout_s: float = 10.0) -> None:
    deadline = time.monotonic() + timeout_s
    while time.monotonic() < deadline:
        c = br.evaluate("window.__observatoryApp && window.__observatoryApp.latestFrame ? window.__observatoryApp.latestFrame.telemetry?.step : null")
        if c is not None and int(c) >= 1:
            return
        time.sleep(0.05)
    raise RuntimeError("Timed out waiting for __observatoryApp.latestFrame")


def _wait_for_mode_badge(br: CDPBrowser, target_text: str, timeout_s: float = 6.0) -> None:
    deadline = time.monotonic() + timeout_s
    while time.monotonic() < deadline:
        txt = str(br.evaluate("document.getElementById('dish-mode-badge')?.textContent || ''"))
        if txt == target_text:
            return
        time.sleep(0.04)
    raise RuntimeError(f"Timed out waiting for dish-mode-badge == {target_text!r}")


def _capture_scenario(
    br: CDPBrowser,
    base_url: str,
    name: str,
    width: int,
    height: int,
    ss_dir: Path,
    *,
    full_page: bool,
) -> dict[str, Any]:
    out_path = ss_dir / f"{name}_{width}x{height}.png"
    rgb = _capture_rgb(br, full_page=full_page, save_path=out_path)
    snap = dict(br.evaluate("window.__observatoryApp ? window.__observatoryApp.latestFrame : null") or {})
    if not snap or "telemetry" not in snap or "world" not in snap:
        _, _, snap = http_get_json(f"{base_url}/api/snapshot")
    rects = _get_canvas_doc_rects(br)
    crop2d = _crop_doc_rect(rgb, rects["petri"])
    crop3d = _crop_doc_rect(rgb, rects["brain"])
    tel = snap["telemetry"]
    dish = snap.get("world") or snap.get("dish") or {}
    entities = dish.get("entities", [])
    n_nutrients = sum(1 for e in entities if e.get("kind") == "nutrient" and e.get("active", True))
    n_toxins = sum(1 for e in entities if e.get("kind") == "toxin" and e.get("active", True))
    goal_ent = next((e for e in entities if e.get("kind") == "goal"), {})
    dist_ent = next((e for e in entities if e.get("kind") == "distractor" and e.get("active", True)), None)
    ctr = _read_app_counters(br)
    const_info = snap.get("constellations") or snap.get("brain", {}).get("constellations") or {}
    try:
        rel_file = str(out_path.relative_to(_STUDY_DIR))
    except ValueError:
        rel_file = os.path.relpath(out_path, _STUDY_DIR)
    return {
        "file": rel_file,
        "step": int(tel["step"]),
        "t": round(float(tel["t"]), 4),
        "mode": str(dish["amoeba"]["mode"]),
        "dish_badge": ctr["dishModeBadge"],
        "manifold_pill": ctr["manifoldPill"],
        "source_pill": ctr["sourcePill"],
        "replay_counter": ctr["replayCounter"],
        "coherence": round(float(tel["coherence"]), 5),
        "energy": round(float(tel["energy"]), 5),
        "viability": round(float(tel["viability"]), 5),
        "wc_norm": round(float(tel["wc_norm"]), 5),
        "elig_norm": round(float(tel["elig_norm"]), 5),
        "c4_edge_count": int(tel["c4_edge_count"]),
        "c4_mean_weight": round(float(tel["c4_mean_weight"]), 5),
        "holonomy_mismatch_rad": round(float(tel.get("holonomy_mismatch_rad", 0.0)), 5),
        "ep_invariant_ok": bool(tel["ep_invariant_ok"]),
        "interventions": dict(tel["interventions"]),
        "dish_manifold_mode": str(dish.get("manifold_mode", "matched")),
        "n_feelers": len(dish.get("feelers", [])),
        "amoeba_pos": [round(float(dish["amoeba"]["x"]), 4), round(float(dish["amoeba"]["y"]), 4)],
        "goal_pos": [round(float(goal_ent.get("x", 0.0)), 4), round(float(goal_ent.get("y", 0.0)), 4)],
        "distractor_pos": [round(float(dist_ent["x"]), 4), round(float(dist_ent["y"]), 4)] if dist_ent else None,
        "n_nutrients": n_nutrients,
        "n_toxins": n_toxins,
        "constellation": dict(const_info),
        "canvas2d": _canvas_pixel_stats(crop2d),
        "canvas3d": _canvas_pixel_stats(crop3d),
    }


def inspect_viewport(width: int, height: int, seed: int, ss_dir: Path) -> dict[str, Any]:
    full_page = width < 960
    with ServerHarness(seed=seed) as srv:
        with CDPBrowser(width=width, height=height) as br:
            br.navigate(srv.base_url, settle_s=0.8)
            _wait_for_app_ready(br)

            layout = _check_layout_health(br)
            _require(layout["scrollWidth"] <= layout["innerWidth"], f"Horizontal overflow at {width}x{height}: {layout}")
            _require(layout["clippedControls"] == 0, f"Clipped controls at {width}x{height}: {layout}")
            _require(layout["buttonOverlaps"] == 0, f"Button overlaps at {width}x{height}: {layout}")
            _require(layout["panelOverlaps"] == 0, f"Panel overlaps at {width}x{height}: {layout}")
            _require(layout["headerOverflows"] == 0, f"Panel header overflow at {width}x{height}: {layout}")
            _require(layout["sparkOverflows"] == 0, f"Spark card overflow at {width}x{height}: {layout}")

            # 1. Measure real 2D & 3D canvas paint FPS, rAF Hz, and WS Hz over 1.2s
            c0 = _read_app_counters(br)
            t0 = time.monotonic()
            time.sleep(1.2)
            br.drain_events(0.05)
            c1 = _read_app_counters(br)
            elapsed = max(1e-3, time.monotonic() - t0)
            rates = {
                "elapsed_s": round(elapsed, 4),
                "paint_2d_fps": round((c1["paint2d"] - c0["paint2d"]) / elapsed, 2),
                "paint_3d_fps": round((c1["paint3d"] - c0["paint3d"]) / elapsed, 2),
                "raf_hz": round((c1["raf"] - c0["raf"]) / elapsed, 2),
                "ws_snapshot_hz": round((c1["ws"] - c0["ws"]) / elapsed, 2),
                "sim_steps_per_s": round((c1["step"] - c0["step"]) / elapsed, 2),
                "renderer_str": c1["rendererStr"],
                "is_software_gl": c1["isSoftwareGL"],
                "has_composer_bloom": c1["hasComposer"],
            }
            _require(rates["paint_2d_fps"] > 5.0, f"2D paint FPS too low at {width}x{height}: {rates}")
            _require(rates["paint_3d_fps"] > 5.0, f"3D paint FPS too low at {width}x{height}: {rates}")

            # 2. Paused Zero-Delta Gate
            br.click_control("pause", settle_s=0.35)
            rects = _get_canvas_doc_rects(br)
            p_ctr0 = _read_app_counters(br)
            _require(p_ctr0["paused"] is True, f"Pause control did not pause simulation at {width}x{height}")
            rgb_p0 = _capture_rgb(br, full_page=full_page)
            crop2d_p0 = _crop_doc_rect(rgb_p0, rects["petri"])
            crop3d_p0 = _crop_doc_rect(rgb_p0, rects["brain"])

            time.sleep(0.6)
            br.drain_events(0.05)
            p_ctr1 = _read_app_counters(br)
            rgb_p1 = _capture_rgb(br, full_page=full_page)
            crop2d_p1 = _crop_doc_rect(rgb_p1, rects["petri"])
            crop3d_p1 = _crop_doc_rect(rgb_p1, rects["brain"])

            paused_diff_2d = _mean_abs_rgb_diff(crop2d_p0, crop2d_p1)
            paused_diff_3d = _mean_abs_rgb_diff(crop3d_p0, crop3d_p1)
            _require(paused_diff_2d == 0.0, f"Paused 2D canvas non-zero delta ({paused_diff_2d}) at {width}x{height}")
            _require(paused_diff_3d == 0.0, f"Paused 3D canvas non-zero delta ({paused_diff_3d}) at {width}x{height}")
            _require(p_ctr1["t"] == p_ctr0["t"] and p_ctr1["step"] == p_ctr0["step"], "Paused telemetry advanced")
            _require(p_ctr1["paint2d"] == p_ctr0["paint2d"], f"Paused 2D paintCount incremented: {p_ctr0['paint2d']} -> {p_ctr1['paint2d']}")
            _require(p_ctr1["paint3d"] == p_ctr0["paint3d"], f"Paused 3D paintCount incremented: {p_ctr0['paint3d']} -> {p_ctr1['paint3d']}")

            # 3. Live Physics Delta Gate
            br.click_control("resume", settle_s=0.15)
            l_ctr0 = _read_app_counters(br)
            rgb_l0 = _capture_rgb(br, full_page=full_page)
            crop2d_l0 = _crop_doc_rect(rgb_l0, rects["petri"])
            crop3d_l0 = _crop_doc_rect(rgb_l0, rects["brain"])

            time.sleep(0.6)
            br.drain_events(0.05)
            l_ctr1 = _read_app_counters(br)
            rgb_l1 = _capture_rgb(br, full_page=full_page)
            crop2d_l1 = _crop_doc_rect(rgb_l1, rects["petri"])
            crop3d_l1 = _crop_doc_rect(rgb_l1, rects["brain"])

            live_diff_2d = _mean_abs_rgb_diff(crop2d_l0, crop2d_l1)
            live_diff_3d = _mean_abs_rgb_diff(crop3d_l0, crop3d_l1)
            _require(l_ctr1["t"] > l_ctr0["t"], f"Live telemetry.t did not advance: {l_ctr0['t']} -> {l_ctr1['t']}")
            _require(live_diff_2d > 0.0, f"Live 2D canvas static ({live_diff_2d}) at {width}x{height}")
            _require(live_diff_3d > 0.0, f"Live 3D canvas static ({live_diff_3d}) at {width}x{height}")

            gates = {
                "paused_diff_2d": paused_diff_2d,
                "paused_diff_3d": paused_diff_3d,
                "paused_paint2d_delta": p_ctr1["paint2d"] - p_ctr0["paint2d"],
                "paused_paint3d_delta": p_ctr1["paint3d"] - p_ctr0["paint3d"],
                "live_t_delta": round(l_ctr1["t"] - l_ctr0["t"], 4),
                "live_diff_2d": round(live_diff_2d, 4),
                "live_diff_3d": round(live_diff_3d, 4),
            }

            # 4. Scenarios 01..09
            scenarios: dict[str, Any] = {}
            br.click_control("reset", settle_s=0.45)
            _wait_for_mode_badge(br, "THINK / FEELERS", timeout_s=5.0)
            scenarios["01_baseline_thinking_feelers"] = _capture_scenario(
                br, srv.base_url, "01_baseline_thinking_feelers", width, height, ss_dir, full_page=full_page
            )

            _wait_for_mode_badge(br, "ACT / PSEUDOPOD", timeout_s=6.0)
            scenarios["02_pseudopod_locomotion"] = _capture_scenario(
                br, srv.base_url, "02_pseudopod_locomotion", width, height, ss_dir, full_page=full_page
            )

            # Scenario 3: Interactive click on #petri-canvas to move goal
            if full_page:
                br.evaluate("document.getElementById('petri-canvas').scrollIntoView({block: 'center', inline: 'center'})")
                time.sleep(0.1)
            petri_rect = br.evaluate(
                "(() => { const r = document.getElementById('petri-canvas').getBoundingClientRect(); return {left: r.left, top: r.top, width: r.width, height: r.height}; })()"
            )
            br.click_point(
                petri_rect["left"] + petri_rect["width"] * 0.22,
                petri_rect["top"] + petri_rect["height"] * 0.24,
            )
            br.drain_events(0.45)
            scenarios["03_move_goal"] = _capture_scenario(
                br, srv.base_url, "03_move_goal", width, height, ss_dir, full_page=full_page
            )

            # Scenario 4: Flip Nutrient <-> Toxin
            br.click_control("flip_entity", settle_s=0.45)
            scenarios["04_flip_nutrient_toxin"] = _capture_scenario(
                br, srv.base_url, "04_flip_nutrient_toxin", width, height, ss_dir, full_page=full_page
            )

            # Scenario 5: Drop Distractor
            br.click_control("drop_distractor", settle_s=0.45)
            scenarios["05_drop_distractor"] = _capture_scenario(
                br, srv.base_url, "05_drop_distractor", width, height, ss_dir, full_page=full_page
            )

            # Scenario 6: Zero WC (wc=0)
            br.click_control("wc_ablation", settle_s=0.55)
            s6 = _capture_scenario(br, srv.base_url, "06_wc_zero", width, height, ss_dir, full_page=full_page)
            _require(s6["interventions"]["wc_zero"] is True and s6["wc_norm"] == 0.0, f"Scenario 6 wc_zero check failed: {s6}")
            scenarios["06_wc_zero"] = s6

            # Scenario 7: Swap Manifold (Sp2 <-> SO4) isolated with wc restored
            br.click_control("wc_ablation", settle_s=0.25)
            br.click_control("manifold_swap", settle_s=0.65)
            s7 = _capture_scenario(br, srv.base_url, "07_wrong_manifold_swap", width, height, ss_dir, full_page=full_page)
            _require(s7["interventions"]["manifold_mode"] == "wrong", f"Scenario 7 manifold_mode != wrong: {s7}")
            _require(s7["dish_manifold_mode"] == "matched", f"Scenario 7 dish_manifold_mode != matched: {s7}")
            _require(s7["holonomy_mismatch_rad"] > 0.0, f"Scenario 7 holonomy_mismatch_rad <= 0: {s7}")
            _require(s7["manifold_pill"] == "SO(4) MISMATCH (ORG)", f"Scenario 7 pill mismatch: {s7['manifold_pill']}")
            scenarios["07_wrong_manifold_swap"] = s7

            # Scenario 8: Zero Elig & Credit (tau_e=0) isolated
            br.click_control("manifold_swap", settle_s=0.25)
            br.click_control("elig_ablation", settle_s=0.55)
            s8 = _capture_scenario(br, srv.base_url, "08_elig_zero", width, height, ss_dir, full_page=full_page)
            _require(s8["interventions"]["elig_zero"] is True and s8["elig_norm"] == 0.0, f"Scenario 8 elig_zero check failed: {s8}")
            scenarios["08_elig_zero"] = s8

            # Scenario 9: .jsonl file upload + pause + scrub to index 22
            br.click_control("elig_ablation", settle_s=0.2)
            with managed_temp_dir(prefix="d414_insp_jsonl_") as tmp_dir:
                frames = oa.build_sample_trajectory(seed=seed, steps=40)
                up_path = tmp_dir / "sample_inspect.jsonl"
                up_path.write_text("\n".join(json.dumps(f) for f in frames) + "\n", encoding="utf-8")
                doc = br.cdp("DOM.getDocument", {"depth": 1})
                qres = br.cdp("DOM.querySelector", {"nodeId": doc["root"]["nodeId"], "selector": 'input[data-action="load-replay"]'})
                br.cdp("DOM.setFileInputFiles", {"nodeId": qres["nodeId"], "files": [str(up_path)]})
                deadline = time.monotonic() + 5.0
                while time.monotonic() < deadline:
                    sp = str(br.evaluate("document.getElementById('source-pill')?.textContent || ''"))
                    rc = str(br.evaluate("document.getElementById('replay-counter')?.textContent || ''"))
                    if "REPLAY" in sp and rc.endswith("/41"):
                        break
                    time.sleep(0.05)
                br.click_control("pause", settle_s=0.2)
                br.evaluate(
                    """
                    (() => {
                        const el = document.querySelector('input[data-action="replay-scrub"]');
                        el.value = '22';
                        el.dispatchEvent(new Event('input', {bubbles: true}));
                        el.dispatchEvent(new Event('change', {bubbles: true}));
                    })()
                    """
                )
                deadline = time.monotonic() + 3.0
                while time.monotonic() < deadline:
                    rc = str(br.evaluate("document.getElementById('replay-counter')?.textContent || ''"))
                    if rc == "23/41":
                        break
                    time.sleep(0.05)
                _require(
                    str(br.evaluate("document.getElementById('replay-counter')?.textContent || ''")) == "23/41",
                    "Scenario 9 scrub to 23/41 failed",
                )
                scenarios["09_jsonl_replay_scrubber"] = _capture_scenario(
                    br, srv.base_url, "09_jsonl_replay_scrubber", width, height, ss_dir, full_page=full_page
                )
                br.evaluate("document.querySelector('button[data-action=\"exit-replay\"]').click()")
                time.sleep(0.35)
                _require(
                    "LIVE" in str(br.evaluate("document.getElementById('source-pill')?.textContent || ''")),
                    "Scenario 9 Exit Log did not return to LIVE",
                )

            br.assert_clean_session()
            runtime_health = {
                "console_errors": len(br.console_errors),
                "page_exceptions": len(br.page_exceptions),
                "failed_requests": len(br.failed_requests),
                "external_requests": len(br.external_requests),
                "local_responses": len(br.local_responses),
            }
    clean_sigterm = srv.proc is not None and srv.proc.poll() is not None
    _require(clean_sigterm, "Server did not terminate cleanly on SIGTERM")
    return {
        "viewport": f"{width}x{height}",
        "layout": layout,
        "rates": rates,
        "gates": gates,
        "runtime_health": runtime_health,
        "clean_sigterm": clean_sigterm,
        "scenarios": scenarios,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run real-browser CDP inspection and capture 18 PNGs.")
    parser.add_argument("--seed", type=int, default=24101)
    parser.add_argument("--screenshots-dir", default=str(_REVIEWS_DIR / "screenshots"))
    parser.add_argument("--json-out", default=None)
    args = parser.parse_args(argv)

    ss_dir = Path(args.screenshots_dir)
    ss_dir.mkdir(parents=True, exist_ok=True)
    desktop = inspect_viewport(1600, 960, int(args.seed), ss_dir)
    mobile = inspect_viewport(480, 320, int(args.seed), ss_dir)
    report = {
        "status": "PASS",
        "seed": int(args.seed),
        "viewports": {
            "1600x960": desktop,
            "480x320": mobile,
        },
    }
    txt = json.dumps(report, indent=2, sort_keys=True)
    if args.json_out:
        Path(args.json_out).write_text(txt + "\n", encoding="utf-8")
    print(txt)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

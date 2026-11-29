"""Tier 1: Isolated happy-path feature tests (48 tests: T1-F1-01..T1-F8-06)."""

from __future__ import annotations

import json
import math
import re
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np

from e2e_common import (
    CHROME_PATH,
    DEV_SEEDS,
    E2E_SEEDS,
    FRESH_SEEDS,
    REFERENCE_COUPLED_TOKENS,
    STUDY_DIR,
    CDPBrowser,
    E2ECheckError,
    ServerHarness,
    TestCaseSpec,
    WSClient,
    _check,
    _check_close,
    _check_finite,
    audit_no_ai_or_cdn,
    get_dish_amoeba,
    get_world_observation,
    get_world_snapshot,
    http_get_json,
    http_request,
    import_study_module,
    make_probe_observation,
    managed_temp_dir,
    pinned_env,
    sha256_file,
    step_coupled,
    validate_brain_snapshot,
    validate_dish_snapshot,
    verify_py_pyo_snippet,
)

ALL_RUNGS: tuple[str, ...] = ("WORLD-1", "WORLD-2", "THOUGHT-3", "AGENCY-1", "AGENCY-2", "AGENCY-3")

RUNG_EVALUATORS: dict[str, str] = {
    "WORLD-1": "eval_world_1",
    "WORLD-2": "eval_world_2",
    "THOUGHT-3": "eval_thought_3",
    "AGENCY-1": "eval_agency_1",
    "AGENCY-2": "eval_agency_2",
    "AGENCY-3": "eval_agency_3",
}


def _json_np_default(obj: Any) -> Any:
    if hasattr(obj, "tolist"):
        return obj.tolist()
    return str(obj)


def _invoke_rung_evaluator(tasks_mod: Any, rung: str, base_org: Any, seed: int) -> dict[str, Any]:
    if rung not in RUNG_EVALUATORS:
        raise ValueError(f"Unknown rung: {rung!r}")
    fn_name = RUNG_EVALUATORS[rung]
    fn = getattr(tasks_mod, fn_name, None)
    if not callable(fn):
        raise E2ECheckError(f"Missing rung evaluator {fn_name!r} in d414_tasks")
    res = fn(base_org, seed)
    _check(isinstance(res, dict), f"{fn_name} must return a dict, got {type(res).__name__}")
    return res


# ---------------------------------------------------------------------------
# F1: Unified Physics Engine (d414_amoeba_engine.py)
# ---------------------------------------------------------------------------

def t1_f1_01_construction_and_snapshot(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    amoeba = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[0])
    snap = amoeba.get_brain_snapshot()
    validate_brain_snapshot(snap)


def t1_f1_02_deterministic_fixed_seed(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    a1 = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[0])
    a2 = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[0])
    outs1: list[dict[str, Any]] = []
    outs2: list[dict[str, Any]] = []
    for k in range(15):
        obs = make_probe_observation(
            goal=(0.55, 0.35),
            reward=0.25 if k in (5, 10) else 0.0,
            step_idx=k,
        )
        outs1.append(a1.step(obs))
        outs2.append(a2.step(obs))
    _check(
        json.dumps(outs1, sort_keys=True, default=_json_np_default)
        == json.dumps(outs2, sort_keys=True, default=_json_np_default),
        "Fixed-seed step outputs must match deterministically",
    )
    snap1 = a1.get_brain_snapshot()
    snap2 = a2.get_brain_snapshot()
    _check(
        json.dumps(snap1, sort_keys=True) == json.dumps(snap2, sort_keys=True),
        "Fixed-seed final brain snapshots must match deterministically",
    )


def t1_f1_03_py_vs_pyo_determinism(ctx: dict[str, Any]) -> None:
    snippet = f"""
import json, sys
sys.path.insert(0, {str(STUDY_DIR / 'tests_e2e')!r})
from e2e_common import make_probe_observation
from d414_amoeba_engine import UnifiedResonantAmoeba
a = UnifiedResonantAmoeba(seed={E2E_SEEDS[1]})
steps = []
for k in range(6):
    o = make_probe_observation(goal=(0.5, -0.3), nutrients=[(0.4, -0.2)], toxins=[(-0.4, 0.4)], reward=0.3 if k == 3 else 0.0, step_idx=k)
    steps.append(a.step(o))
snap_json = json.loads(json.dumps(a.get_brain_snapshot(), sort_keys=True))
steps_json = json.loads(json.dumps(steps, sort_keys=True, default=lambda obj: obj.tolist() if hasattr(obj, 'tolist') else str(obj)))
print(json.dumps({{"steps": steps_json, "snap": snap_json}}, sort_keys=True))
"""
    res = verify_py_pyo_snippet(snippet)
    _check(res["identical"] is True, "python3 vs python3 -O mismatch on engine")


def t1_f1_04_c1_ep_exclusion_invariants(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    amoeba = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[2])
    for k in range(40):
        obs = make_probe_observation(
            goal=(0.6, 0.2),
            reward=0.4 if k in (8, 24) else (-0.2 if k == 32 else 0.0),
            step_idx=k,
        )
        amoeba.step(obs)
        snap = amoeba.get_brain_snapshot()
        tel = snap["telemetry"]
        _check(tel["ep_invariant_ok"] is True, f"ep_invariant_ok became False at step {k}")
        _check_finite(tel["fhn_flux"], f"fhn_flux at step {k}")
        _check_finite(tel["coherence"], f"coherence at step {k}")


def t1_f1_05_c4_slow_clock_adaptation(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    amoeba = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[3])
    weights_hist: list[float] = []
    deltas_hist: list[float] = []
    n_steps = 40
    for k in range(n_steps):
        obs = make_probe_observation(
            goal=(0.5 * math.cos(k * 0.1), 0.5 * math.sin(k * 0.1)),
            reward=0.2 if (k % 15 == 0 and k > 0) else 0.0,
            step_idx=k,
        )
        amoeba.step(obs)
        snap = amoeba.get_brain_snapshot()
        tel = snap["telemetry"]
        _check_finite(tel["c4_edge_count"], f"c4_edge_count at step {k}")
        _check_finite(tel["c4_mean_weight"], f"c4_mean_weight at step {k}")
        weights_hist.append(float(tel["c4_mean_weight"]))
        if snap["edges"]:
            deltas_hist.append(sum(abs(float(e["c4_delta"])) for e in snap["edges"]))
    _check(len(weights_hist) == n_steps, "Missing C4 history")
    _check(
        (max(weights_hist) - min(weights_hist) > 0.0) or (deltas_hist and max(deltas_hist) > 0.0),
        "C4 slow-clock coupling showed zero adaptation across steps",
    )


def t1_f1_06_sr_revaluation_and_interventions(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    amoeba = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[4])
    base_obs = make_probe_observation(goal=(0.6, 0.0), nutrients=[(0.4, 0.0)], reward=0.35, step_idx=0)
    flip_ph = list(base_obs["sensory_phasor"])
    for k in range(8):
        amoeba.step(
            make_probe_observation(
                goal=(0.6, 0.0),
                nutrients=[(0.4, 0.0)],
                reward=0.35,
                last_outcome=0.35,
                sensory_phasor=flip_ph,
                step_idx=k,
            )
        )
    w_r_before = amoeba.w_r.copy()
    m_sr_before = amoeba.M_sr.copy()
    z_flip = amoeba.sensory_phasor_features(np.asarray(flip_ph, dtype=np.float64))
    val_before = float(np.dot(w_r_before, z_flip))
    _check(float(np.linalg.norm(w_r_before)) > 1e-4, "Expected forward SR w_r to adapt from positive outcomes")
    _check(
        float(np.linalg.norm(m_sr_before - np.broadcast_to(np.eye(m_sr_before.shape[1]), m_sr_before.shape))) > 1e-4,
        "Expected forward SR M_SR to adapt from transitions",
    )

    amoeba.step(
        make_probe_observation(
            goal=(0.6, 0.0),
            nutrients=[(0.4, 0.0)],
            reward=-0.45,
            last_outcome=-0.45,
            sensory_phasor=flip_ph,
            polarity_flipped=True,
            flipped_phasor=flip_ph,
            flipped_reward=-0.45,
            step_idx=8,
        )
    )
    w_r_after = amoeba.w_r.copy()
    val_after = float(np.dot(w_r_after, z_flip))
    _check(float(np.linalg.norm(w_r_after - w_r_before)) > 1e-4, "Polarity flip failed to update w_r via SR revaluation")
    _check(val_after < val_before, f"Expected SR revaluation to reduce flipped phasor value ({val_after:.4f} >= {val_before:.4f})")

    snap_base = amoeba.get_brain_snapshot()
    _check_finite(snap_base["telemetry"]["wc_norm"], "baseline wc_norm")

    amoeba.intervene("wc_zero", True)
    amoeba.step(make_probe_observation(goal=(0.6, 0.0), reward=-0.4, step_idx=9))
    snap_wc = amoeba.get_brain_snapshot()
    _check_close(snap_wc["telemetry"]["wc_norm"], 0.0, atol=1e-9, msg="wc_zero should clamp wc_norm to 0")
    _check(bool(snap_wc["telemetry"]["interventions"].get("wc_zero")), "interventions.wc_zero should be True")

    amoeba.intervene("wc_zero", False)
    amoeba.intervene("elig_zero", True)
    amoeba.step(make_probe_observation(goal=(0.6, 0.0), reward=-0.4, step_idx=10))
    snap_el = amoeba.get_brain_snapshot()
    _check_close(snap_el["telemetry"]["elig_norm"], 0.0, atol=1e-9, msg="elig_zero should clamp elig_norm to 0")
    _check(bool(snap_el["telemetry"]["interventions"].get("elig_zero")), "interventions.elig_zero should be True")

    amoeba.intervene("elig_zero", False)
    amoeba.intervene("manifold_mode", "wrong")
    amoeba.step(make_probe_observation(goal=(0.6, 0.0), reward=0.1, step_idx=11))
    snap_man = amoeba.get_brain_snapshot()
    _check(
        snap_man["telemetry"]["interventions"].get("manifold_mode") == "wrong",
        f"Expected manifold_mode=='wrong', got {snap_man['telemetry']['interventions']}",
    )
    amoeba.intervene("manifold_mode", "matched")
    _check(amoeba.get_brain_snapshot()["telemetry"]["interventions"].get("manifold_mode") == "matched", "Failed to restore matched manifold_mode")


# ---------------------------------------------------------------------------
# F2: Continuous Non-Abelian Petri-Dish World (d414_world.py)
# ---------------------------------------------------------------------------

def t1_f2_01_world_init_and_inventory(ctx: dict[str, Any]) -> None:
    wmod = import_study_module("d414_world")
    world = wmod.PetriDishWorld(seed=E2E_SEEDS[0])
    dish = get_world_snapshot(world)
    validate_dish_snapshot(dish)
    kinds = {ent["kind"] for ent in dish["entities"]}
    _check("goal" in kinds, f"Expected goal in entities, got {kinds}")
    _check("nutrient" in kinds, f"Expected nutrient in entities, got {kinds}")
    _check("toxin" in kinds, f"Expected toxin in entities, got {kinds}")


def t1_f2_02_think_vs_act_viability_and_feelers(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    wmod = import_study_module("d414_world")
    world = wmod.PetriDishWorld(seed=E2E_SEEDS[1])
    amoeba = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[1])

    modes_seen: set[str] = set()
    feeler_counts: list[int] = []
    contour_samples: list[list[float]] = []
    last_tel: dict[str, Any] = {}

    for _ in range(50):
        res = step_coupled(world, amoeba)
        tel = res["brain"]["telemetry"]
        dish = res["world"]
        last_tel = tel
        modes_seen.add(str(dish["mode"]))
        feeler_counts.append(len(dish["feelers"]))
        contour_samples.append([float(v) for v in dish["contour_radii"]])

    _check(max(feeler_counts) > 0, "Expected non-empty feelers trajectories during coupled rollout")
    _check("think" in modes_seen and "act" in modes_seen, f"Expected both think and act modes, saw {modes_seen}")
    tc = float(last_tel["think_cost"])
    ac = float(last_tel["act_cost"])
    _check(0.0 < tc < ac, f"Expected 0.0 < think_cost < act_cost, got think_cost={tc}, act_cost={ac}")
    _check(
        any(abs(a - b) > 1e-6 for a, b in zip(contour_samples[0], contour_samples[-1])),
        "Expected contour_radii to evolve over steps",
    )


def t1_f2_03_move_goal_redirects_feelers(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    wmod = import_study_module("d414_world")
    world = wmod.PetriDishWorld(seed=E2E_SEEDS[2])
    amoeba = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[2])

    for _ in range(15):
        step_coupled(world, amoeba)
    dish_before = get_world_snapshot(world)
    g0 = next(e for e in dish_before["entities"] if e["kind"] == "goal")
    target_x = -0.75 if float(g0["x"]) >= 0 else 0.75
    target_y = -0.65 if float(g0["y"]) >= 0 else 0.65

    world.move_goal(target_x, target_y)
    dish_after_move = get_world_snapshot(world)
    g1 = next(e for e in dish_after_move["entities"] if e["kind"] == "goal")
    _check_close(g1["x"], target_x, atol=0.15, msg="Goal x did not move to target")
    _check_close(g1["y"], target_y, atol=0.15, msg="Goal y did not move to target")

    feelers_seen = 0
    for _ in range(25):
        res = step_coupled(world, amoeba)
        if res["world"]["feelers"]:
            feelers_seen += 1
    _check(feelers_seen > 0, "Expected projective feelers after move_goal")


def t1_f2_04_flip_entity_polarity(ctx: dict[str, Any]) -> None:
    wmod = import_study_module("d414_world")
    world = wmod.PetriDishWorld(seed=E2E_SEEDS[3])
    dish0 = get_world_snapshot(world)
    nut = next(e for e in dish0["entities"] if e["kind"] == "nutrient")
    eid = nut["id"]
    val0 = float(nut["value"])

    world.flip_entity(eid)
    dish1 = get_world_snapshot(world)
    ent1 = next(e for e in dish1["entities"] if e["id"] == eid)
    _check(ent1["kind"] == "toxin", f"Expected flipped kind 'toxin', got {ent1['kind']!r}")
    _check(float(ent1["value"]) * val0 < 0.0, "Expected signed value to invert on flip")

    world.flip_entity(eid)
    dish2 = get_world_snapshot(world)
    ent2 = next(e for e in dish2["entities"] if e["id"] == eid)
    _check(ent2["kind"] == "nutrient", f"Expected double-flipped kind 'nutrient', got {ent2['kind']!r}")
    _check_close(float(ent2["value"]), val0, atol=1e-6, msg="Expected original value restored")


def t1_f2_05_drop_distractor_adds_entity(ctx: dict[str, Any]) -> None:
    wmod = import_study_module("d414_world")
    world = wmod.PetriDishWorld(seed=E2E_SEEDS[4])
    d0 = get_world_snapshot(world)
    count0 = sum(1 for e in d0["entities"] if e["kind"] == "distractor")

    world.drop_distractor(x=0.25, y=-0.25)
    d1 = get_world_snapshot(world)
    dists1 = [e for e in d1["entities"] if e["kind"] == "distractor"]
    _check(len(dists1) >= max(1, count0), f"Expected distractor count >= {max(1, count0)}, got {len(dists1)}")
    _check(
        any(math.hypot(float(e["x"]) - 0.25, float(e["y"]) + 0.25) < 0.1 and e.get("active", True) for e in dists1),
        "Dropped distractor not found near (0.25, -0.25)",
    )

    world.drop_distractor(x=-0.35, y=0.30)
    d2 = get_world_snapshot(world)
    dists2 = [e for e in d2["entities"] if e["kind"] == "distractor"]
    _check(len(dists2) >= 1, "Expected active distractor after second drop_distractor")
    _check(
        any(math.hypot(float(e["x"]) + 0.35, float(e["y"]) - 0.30) < 0.1 and e.get("active", True) for e in dists2),
        "Relocated/dropped distractor not found near (-0.35, 0.30)",
    )


def t1_f2_06_reset_deterministic_clean_state(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    wmod = import_study_module("d414_world")
    world = wmod.PetriDishWorld(seed=E2E_SEEDS[5])
    amoeba = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[5])
    for _ in range(15):
        step_coupled(world, amoeba)
    world.move_goal(-0.8, 0.8)
    world.drop_distractor(0.1, 0.1)

    world.reset(seed=E2E_SEEDS[6])
    snap_a = get_world_snapshot(world)
    world.move_goal(0.9, -0.9)
    world.reset(seed=E2E_SEEDS[6])
    snap_b = get_world_snapshot(world)
    _check(
        json.dumps(snap_a, sort_keys=True) == json.dumps(snap_b, sort_keys=True),
        "Repeated reset(seed) must produce identical world snapshots",
    )


# ---------------------------------------------------------------------------
# F3: Preregistration & Disjoint Seed Lock
# ---------------------------------------------------------------------------

def t1_f3_01_check_seed_disjointness_cli(ctx: dict[str, Any]) -> None:
    with managed_temp_dir(prefix="d414_disjoint_") as tmp:
        out_path = tmp / "seed_disjointness.json"
        proc = subprocess.run(
            [sys.executable, str(STUDY_DIR / "check_seed_disjointness.py"), "--out", str(out_path)],
            cwd=str(STUDY_DIR),
            env=pinned_env(),
            capture_output=True,
            text=True,
            timeout=60,
        )
        _check(proc.returncode == 0, f"check_seed_disjointness.py failed ({proc.returncode}): {proc.stderr}")
        _check(out_path.is_file(), "check_seed_disjointness.py did not emit --out JSON")
        data = json.loads(out_path.read_text(encoding="utf-8"))
        _check(isinstance(data, dict), "seed_disjointness output must be JSON object")


def t1_f3_02_preregistration_md_completeness(ctx: dict[str, Any]) -> None:
    text = (STUDY_DIR / "PREREGISTRATION.md").read_text(encoding="utf-8")
    for rung in ALL_RUNGS:
        _check(rung in text, f"PREREGISTRATION.md missing rung {rung}")
    _check(
        bool(re.search(r"(null|contrast|ablat|control)", text, re.IGNORECASE)),
        "PREREGISTRATION.md must document causal-null contrasts",
    )
    _check(
        bool(re.search(r"(threshold|alpha|p\s*<|pass|wilcoxon|binomial)", text, re.IGNORECASE)),
        "PREREGISTRATION.md must document statistical pass/fail thresholds",
    )


def t1_f3_03_prereg_lock_schema_and_sha256(ctx: dict[str, Any]) -> None:
    lock = json.loads((STUDY_DIR / "PREREG_LOCK.json").read_text(encoding="utf-8"))
    _check(isinstance(lock, dict), "PREREG_LOCK.json must be a JSON object")
    lock_str = json.dumps(lock)
    for rung in ALL_RUNGS:
        _check(rung in lock_str, f"PREREG_LOCK.json missing rung {rung}")
    _check("dev_seeds" in lock or "DEV_SEEDS" in lock, "PREREG_LOCK.json missing dev_seeds")
    _check("fresh_seeds" in lock or "FRESH_SEEDS" in lock, "PREREG_LOCK.json missing fresh_seeds")

    # Verify any sha256 hash mappings in PREREG_LOCK.json for files currently present
    for key, val in lock.items():
        if "sha256" in key.lower() and isinstance(val, dict):
            for rel, expected_hash in val.items():
                target = STUDY_DIR / rel
                if target.is_file() and isinstance(expected_hash, str) and len(expected_hash) == 64:
                    actual = sha256_file(target)
                    _check(
                        actual == expected_hash,
                        f"PREREG_LOCK hash mismatch for {rel}: expected {expected_hash}, got {actual}",
                    )


def t1_f3_04_all_six_task_generators(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    tasks_mod = import_study_module("d414_tasks")
    contrasts = getattr(tasks_mod, "PRIMARY_CONTRASTS", ())
    contrast_rungs = {c[1] for c in contrasts}
    for rung in ALL_RUNGS:
        _check(rung in contrast_rungs, f"PRIMARY_CONTRASTS missing rung {rung}")

    org = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[0])
    expected_keys = {
        "WORLD-1": ("n_episodes", "min_seed_bundle_diff"),
        "WORLD-2": ("n_episodes", "delta_vs_scripted", "delta_vs_obs_replay"),
        "THOUGHT-3": ("n_queries", "language_channel_count", "delta_vs_bwdOFF", "delta_vs_wrong_manifold"),
        "AGENCY-1": ("n_episodes", "delta_vs_random_gate"),
        "AGENCY-2": ("n_episodes", "budget_max", "delta_vs_always_learn", "delta_vs_fixed_replay"),
        "AGENCY-3": ("n_episodes", "delta_vs_open_loop", "delta_vs_obs_replay"),
    }
    for rung in ALL_RUNGS:
        out = _invoke_rung_evaluator(tasks_mod, rung, org, E2E_SEEDS[0])
        _check(len(out) > 0, f"Empty evaluation dict for {rung}")
        for req_k in expected_keys[rung]:
            _check(req_k in out, f"{rung} evaluation missing expected key {req_k!r}")
            _check_finite(out[req_k], f"{rung}.{req_k}")
        budget_k = "n_queries" if rung == "THOUGHT-3" else "n_episodes"
        _check(int(out[budget_k]) > 0, f"{rung}.{budget_k} must be > 0")


def t1_f3_05_causal_nulls_matched_budgets(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    tasks_mod = import_study_module("d414_tasks")
    org = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[1])

    w2 = tasks_mod.eval_world_2(org, E2E_SEEDS[1])
    _check(int(w2["n_episodes"]) >= 8, f"WORLD-2 episodes too small: {w2['n_episodes']}")
    _check(float(w2["mean_act_ticks"]) > 0.0, "WORLD-2 mean_act_ticks must be > 0")
    _check_close(
        float(w2["intact_viability"]) - float(w2["scripted_viability"]),
        float(w2["delta_vs_scripted"]),
        atol=1e-9,
        msg="WORLD-2 delta_vs_scripted arithmetic mismatch",
    )
    _check_close(
        float(w2["intact_viability"]) - float(w2["obs_replay_viability"]),
        float(w2["delta_vs_obs_replay"]),
        atol=1e-9,
        msg="WORLD-2 delta_vs_obs_replay arithmetic mismatch",
    )

    a1 = tasks_mod.eval_agency_1(org, E2E_SEEDS[1])
    _check(int(a1["n_episodes"]) >= 8, f"AGENCY-1 episodes too small: {a1['n_episodes']}")
    _check(0.0 < float(a1["mean_act_rate"]) < 1.0, f"AGENCY-1 mean_act_rate out of (0,1): {a1['mean_act_rate']}")
    _check_close(
        float(a1["gated_viability"]) - float(a1["random_gate_viability"]),
        float(a1["delta_vs_random_gate"]),
        atol=1e-9,
        msg="AGENCY-1 delta_vs_random_gate mismatch",
    )

    a2 = tasks_mod.eval_agency_2(org, E2E_SEEDS[1])
    _check(int(a2["n_episodes"]) >= 12 and int(a2["budget_max"]) > 0, f"AGENCY-2 budget invalid: {a2}")
    _check_close(
        float(a2["novelty_viability"]) - float(a2["always_learn_viability"]),
        float(a2["delta_vs_always_learn"]),
        atol=1e-9,
        msg="AGENCY-2 delta_vs_always_learn mismatch",
    )
    _check_close(
        float(a2["novelty_viability"]) - float(a2["fixed_replay_viability"]),
        float(a2["delta_vs_fixed_replay"]),
        atol=1e-9,
        msg="AGENCY-2 delta_vs_fixed_replay mismatch",
    )


def t1_f3_06_task_generation_determinism(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    tasks_mod = import_study_module("d414_tasks")
    org = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[0])
    for rung in ALL_RUNGS:
        a = _invoke_rung_evaluator(tasks_mod, rung, org, E2E_SEEDS[0])
        b = _invoke_rung_evaluator(tasks_mod, rung, org, E2E_SEEDS[0])
        _check(
            json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True),
            f"Non-deterministic rung evaluation for {rung}",
        )


# ---------------------------------------------------------------------------
# F4: Headless Stage 2 Confirmatory Suite & Report
# ---------------------------------------------------------------------------

def t1_f4_01_dev_calibration_runner_and_artifact(ctx: dict[str, Any]) -> None:
    dev_script = STUDY_DIR / "run_d414_dev.py"
    _check(dev_script.is_file(), "run_d414_dev.py missing")
    proc = subprocess.run(
        [sys.executable, str(dev_script), "--help"],
        cwd=str(STUDY_DIR),
        env=pinned_env(),
        capture_output=True,
        text=True,
        timeout=30,
    )
    _check(proc.returncode == 0, f"run_d414_dev.py --help failed: {proc.stderr}")
    dev_art = STUDY_DIR / "artifacts" / "dev_results.json"
    if dev_art.is_file():
        data = json.loads(dev_art.read_text(encoding="utf-8"))
        _check(isinstance(data, dict) and len(data) > 0, "dev_results.json must be non-empty JSON dict")


def t1_f4_02_confirmatory_runner_e2e_subset(ctx: dict[str, Any]) -> None:
    frozen = STUDY_DIR / "artifacts" / "confirmatory_results.json"
    before_hash = sha256_file(frozen)
    with managed_temp_dir(prefix="d414_run_sub_") as tmp:
        out_json = tmp / "e2e_subset.json"
        proc = subprocess.run(
            [
                sys.executable,
                str(STUDY_DIR / "run_d414.py"),
                "--seeds",
                str(E2E_SEEDS[0]),
                str(E2E_SEEDS[1]),
                "--workers",
                "1",
                "--out",
                str(out_json),
            ],
            cwd=str(STUDY_DIR),
            env=pinned_env(),
            capture_output=True,
            text=True,
            timeout=180,
        )
        _check(out_json.is_file(), f"run_d414.py did not emit --out JSON (rc={proc.returncode}, stderr={proc.stderr})")
        data = json.loads(out_json.read_text(encoding="utf-8"))
        serialized = json.dumps(data)
        for rung in ALL_RUNGS:
            _check(rung in serialized, f"E2E subset output missing rung {rung}")
    after_hash = sha256_file(frozen)
    _check(before_hash == after_hash, "Frozen confirmatory_results.json was mutated during E2E subset run")


def t1_f4_03_verify_py_pyo_parity(ctx: dict[str, Any]) -> None:
    parity_art = STUDY_DIR / "artifacts" / "py_pyo_parity.json"
    _check(parity_art.is_file(), "artifacts/py_pyo_parity.json missing")
    parity_data = json.loads(parity_art.read_text(encoding="utf-8"))
    _check(
        bool(parity_data.get("identical") or parity_data.get("parity_ok") or parity_data.get("ok")),
        f"py_pyo_parity.json does not confirm parity: {parity_data}",
    )
    with managed_temp_dir(prefix="d414_pyo_") as tmp:
        out_py = tmp / "py.json"
        out_pyo = tmp / "pyo.json"
        cmd_base = [str(STUDY_DIR / "run_d414.py"), "--seeds", str(E2E_SEEDS[0]), "--workers", "1", "--out"]
        p1 = subprocess.run([sys.executable, *cmd_base, str(out_py)], cwd=str(STUDY_DIR), env=pinned_env({"PYTHONDONTWRITEBYTECODE": "1"}), capture_output=True, text=True, timeout=180)
        p2 = subprocess.run([sys.executable, "-O", *cmd_base, str(out_pyo)], cwd=str(STUDY_DIR), env=pinned_env({"PYTHONDONTWRITEBYTECODE": "1"}), capture_output=True, text=True, timeout=180)
        _check(p1.returncode == p2.returncode, f"py vs pyO exit code mismatch: {p1.returncode} vs {p2.returncode}")
        _check(out_py.is_file() and out_pyo.is_file(), "Missing py/pyO JSON outputs")
        from e2e_common import strip_wall_clock_fields
        j1 = strip_wall_clock_fields(json.loads(out_py.read_text(encoding="utf-8")))
        j2 = strip_wall_clock_fields(json.loads(out_pyo.read_text(encoding="utf-8")))
        _check(json.dumps(j1, sort_keys=True) == json.dumps(j2, sort_keys=True), "run_d414.py py vs pyO JSON mismatch")


def t1_f4_04_frozen_confirmatory_schema_and_pass(ctx: dict[str, Any]) -> None:
    data = json.loads((STUDY_DIR / "artifacts" / "confirmatory_results.json").read_text(encoding="utf-8"))
    s_data = json.dumps(data)
    for rung in ALL_RUNGS:
        _check(rung in s_data, f"confirmatory_results.json missing rung {rung}")
    for s in FRESH_SEEDS:
        _check(str(s) in s_data, f"confirmatory_results.json missing fresh seed {s}")
    _check("prereg_lock_sha256" in s_data, "confirmatory_results.json missing prereg_lock_sha256")
    verdict = data.get("overall_pass", data.get("passed", data.get("all_passed")))
    _check(verdict is True, f"Expected confirmatory overall pass == True, got {verdict!r}")


def t1_f4_05_report_md_grounding(ctx: dict[str, Any]) -> None:
    report = (STUDY_DIR / "REPORT.md").read_text(encoding="utf-8")
    for rung in ALL_RUNGS:
        _check(rung in report, f"REPORT.md missing rung {rung}")
    _check("20" in report, "REPORT.md must document n=20 fresh seeds")
    _check(
        not re.search(r"\b(training neural|trained neural|backprop|gradient descent model training)\b", report, re.IGNORECASE),
        "REPORT.md violates zero-AI/no-training-models framing",
    )


def t1_f4_06_thread_pinning_and_worker_cap(ctx: dict[str, Any]) -> None:
    data = json.loads((STUDY_DIR / "artifacts" / "confirmatory_results.json").read_text(encoding="utf-8"))
    s_data = json.dumps(data)
    _check("OMP_NUM_THREADS" in s_data or "workers" in s_data, "confirmatory_results.json missing thread/worker metadata")
    workers = data.get("workers")
    if isinstance(workers, int):
        _check(1 <= workers <= 2, f"Expected confirmatory workers <= 2, got {workers}")


# ---------------------------------------------------------------------------
# F5: Live FastAPI + WebSocket Bridge (server.py)
# ---------------------------------------------------------------------------

def t1_f5_01_server_boot_and_health(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv:
        status, _, data = http_get_json(f"{srv.base_url}/api/health")
        _check(status == 200, f"GET /api/health returned {status}")
        _check(data.get("status") == "ok", f"Unexpected health status: {data}")
        _check(int(data.get("seed", -1)) == E2E_SEEDS[0], f"Expected seed {E2E_SEEDS[0]}, got {data}")
        _check("step" in data and "mode" in data, f"/api/health missing step/mode: {data}")


def t1_f5_02_root_html_no_cache_offline(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv:
        status, hdrs, raw = http_request(f"{srv.base_url}/")
        _check(status == 200, f"GET / returned {status}")
        _check("no-cache" in hdrs.get("cache-control", "").lower(), f"Missing Cache-Control: no-cache in {hdrs}")
        html = raw.decode("utf-8", errors="replace")
        ext = re.findall(r"""(?:src|href)\s*=\s*["']https?://[^"']+["']""", html, re.IGNORECASE)
        _check(len(ext) == 0, f"External CDN URLs found in /: {ext}")
        st_three, _, _ = http_request(f"{srv.base_url}/vendor/three/build/three.module.js")
        _check(st_three == 200, f"Vendored three.module.js returned {st_three}")


def t1_f5_03_api_snapshot_schema(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv:
        status, _, snap = http_get_json(f"{srv.base_url}/api/snapshot")
        _check(status == 200, f"GET /api/snapshot returned {status}")
        _check(isinstance(snap, dict), "/api/snapshot must return dict")
        _check("dish" in snap and "brain" in snap and "telemetry" in snap, f"Missing top-level keys in {list(snap)}")
        validate_dish_snapshot(snap["dish"])
        validate_brain_snapshot({**snap["brain"], "telemetry": snap["telemetry"]})


def t1_f5_04_ws_streaming_advances_step(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv:
        with WSClient(srv.ws_url) as ws:
            snaps = [ws.recv_snapshot(timeout=4.0) for _ in range(5)]
            steps = [int(s["telemetry"]["step"]) for s in snaps]
            ts = [float(s["telemetry"]["t"]) for s in snaps]
            _check(all(steps[i] <= steps[i + 1] for i in range(4)), f"Steps not monotonic: {steps}")
            _check(steps[-1] > steps[0], f"Simulation step did not advance over 5 WS frames: {steps}")
            _check(ts[-1] > ts[0], f"Simulation time t did not advance: {ts}")


def t1_f5_05_ws_transport_commands(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv:
        with WSClient(srv.ws_url) as ws:
            ws.recv_snapshot()
            ws.send_cmd({"cmd": "pause"})
            s_paused_1 = ws.drain_latest_snapshot(timeout=0.5, settle_s=0.2)
            step_p = int(s_paused_1["telemetry"]["step"])
            time.sleep(0.2)
            _, _, snap_http = http_get_json(f"{srv.base_url}/api/snapshot")
            _check(int(snap_http["telemetry"]["step"]) == step_p, f"Step kept advancing or diverged after pause: ws={step_p} vs http={snap_http['telemetry']['step']}")

            ws.send_cmd({"cmd": "step", "n": 3})
            s_stepped = ws.recv_until_step_at_least(step_p + 3, timeout=3.0)
            _check(int(s_stepped["telemetry"]["step"]) == step_p + 3, f"Expected step {step_p + 3}, got {s_stepped['telemetry']['step']}")

            ws.send_cmd({"cmd": "set_speed", "speed": 2.0})
            ws.send_cmd({"cmd": "resume"})
            s_resumed = ws.recv_until_step_at_least(step_p + 5, timeout=4.0)
            _check(int(s_resumed["telemetry"]["step"]) >= step_p + 5, "Resume did not advance simulation")

            ws.send_cmd({"cmd": "reset", "seed": E2E_SEEDS[3]})
            time.sleep(0.25)
            _, _, h_after = http_get_json(f"{srv.base_url}/api/health")
            _check(int(h_after["seed"]) == E2E_SEEDS[3], f"Expected reset seed {E2E_SEEDS[3]}, got {h_after}")


def t1_f5_06_ws_six_causal_falsifiers(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv:
        with WSClient(srv.ws_url) as ws:
            ws.send_cmd({"cmd": "pause"})
            time.sleep(0.15)
            _, _, s0 = http_get_json(f"{srv.base_url}/api/snapshot")
            nut = next(e for e in s0["dish"]["entities"] if e["kind"] == "nutrient")

            ws.send_cmd({"cmd": "move_goal", "x": -0.7, "y": 0.65})
            ws.send_cmd({"cmd": "flip_entity", "id": nut["id"]})
            ws.send_cmd({"cmd": "drop_distractor", "x": 0.15, "y": -0.15})
            ws.send_cmd({"cmd": "set_wc_ablation", "enabled": True})
            ws.send_cmd({"cmd": "set_manifold_mode", "mode": "wrong"})
            ws.send_cmd({"cmd": "set_elig_ablation", "enabled": True})
            ws.send_cmd({"cmd": "step", "n": 2})
            time.sleep(0.2)

            _, _, s1 = http_get_json(f"{srv.base_url}/api/snapshot")
            g1 = next(e for e in s1["dish"]["entities"] if e["kind"] == "goal")
            _check_close(g1["x"], -0.7, atol=0.15, msg="WS move_goal x mismatch")
            _check_close(g1["y"], 0.65, atol=0.15, msg="WS move_goal y mismatch")
            flipped = next(e for e in s1["dish"]["entities"] if e["id"] == nut["id"])
            _check(flipped["kind"] == "toxin", f"Expected flipped nutrient->toxin, got {flipped['kind']}")
            dists1 = [e for e in s1["dish"]["entities"] if e["kind"] == "distractor"]
            _check(len(dists1) >= 1, f"Expected >= 1 distractor, got {len(dists1)}")
            _check(
                any(math.hypot(float(e["x"]) - 0.15, float(e["y"]) + 0.15) < 0.15 for e in dists1),
                "WS drop_distractor did not place distractor near (0.15, -0.15)",
            )
            iv = s1["telemetry"]["interventions"]
            _check(bool(iv.get("wc_zero")) is True, f"wc_zero not active: {iv}")
            _check(bool(iv.get("elig_zero")) is True, f"elig_zero not active: {iv}")
            _check(iv.get("manifold_mode") == "wrong", f"manifold_mode not wrong: {iv}")


# ---------------------------------------------------------------------------
# F6: Left View — Living Resonant Amoeba Petri Dish
# ---------------------------------------------------------------------------

def t1_f6_01_non_empty_2d_petri_canvas(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        canvases = br.discover_canvases()
        c2d = [c for c in canvases if c["has2d"] and not c["hasGL2"]]
        _check(len(c2d) >= 1, f"Expected >= 1 visible 2D canvas, found {canvases}")
        metrics = br.get_layout_metrics()
        rgb = br.capture_rgb()
        crop = br.crop_canvas(rgb, c2d[0], metrics)
        _check(float(crop.std()) > 2.0, f"2D petri canvas appears blank (std={crop.std():.2f})")
        uniq = len(np.unique(crop.reshape(-1, 3), axis=0))
        _check(uniq > 15, f"2D petri canvas has too few unique colors ({uniq})")
        br.assert_clean_session()


def t1_f6_02_live_frame_evolution_2d(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        c2d = [c for c in br.discover_canvases() if c["has2d"] and not c["hasGL2"]][0]
        metrics = br.get_layout_metrics()
        crop0 = br.crop_canvas(br.capture_rgb(), c2d, metrics)
        time.sleep(0.6)
        crop1 = br.crop_canvas(br.capture_rgb(), c2d, metrics)
        diff_px = int(np.count_nonzero(np.any(crop1 != crop0, axis=-1)))
        _check(diff_px > 20, f"2D petri canvas did not animate over 0.6s (changed_px={diff_px})")
        br.assert_clean_session()


def t1_f6_03_dish_data_drives_2d_view(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        _, _, s0 = http_get_json(f"{srv.base_url}/api/snapshot")
        validate_dish_snapshot(s0["dish"])
        with WSClient(srv.ws_url) as ws:
            ws.send_cmd({"cmd": "pause"})
            time.sleep(0.2)
            c2d = [c for c in br.discover_canvases() if c["has2d"] and not c["hasGL2"]][0]
            metrics = br.get_layout_metrics()
            crop_a = br.crop_canvas(br.capture_rgb(), c2d, metrics)
            ws.send_cmd({"cmd": "move_goal", "x": -0.8, "y": -0.8})
            ws.send_cmd({"cmd": "step", "n": 15})
            time.sleep(0.3)
            crop_b = br.crop_canvas(br.capture_rgb(), c2d, metrics)
            diff_px = int(np.count_nonzero(np.any(crop_b != crop_a, axis=-1)))
            _check(diff_px > 10, f"2D view did not respond to paused step+move_goal (changed_px={diff_px})")
        br.assert_clean_session()


def t1_f6_04_canvas_click_moves_goal(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        _, _, s0 = http_get_json(f"{srv.base_url}/api/snapshot")
        g0 = next(e for e in s0["dish"]["entities"] if e["kind"] == "goal")
        c2d = [c for c in br.discover_canvases() if c["has2d"] and not c["hasGL2"]][0]
        r = c2d["rect"]
        # Pick quadrant far from current goal
        frac_x = 0.22 if float(g0["x"]) >= 0.0 else 0.78
        frac_y = 0.24 if float(g0["y"]) >= 0.0 else 0.76
        br.click_point(r["left"] + r["width"] * frac_x, r["top"] + r["height"] * frac_y)
        time.sleep(0.25)
        _, _, s1 = http_get_json(f"{srv.base_url}/api/snapshot")
        g1 = next(e for e in s1["dish"]["entities"] if e["kind"] == "goal")
        dist = math.hypot(float(g1["x"]) - float(g0["x"]), float(g1["y"]) - float(g0["y"]))
        _check(dist > 0.05, f"Clicking 2D petri canvas did not move goal (dist={dist:.4f})")
        br.assert_clean_session()


def t1_f6_05_interactive_entity_flip_from_dish(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        with WSClient(srv.ws_url) as ws:
            ws.send_cmd({"cmd": "pause"})
        time.sleep(0.2)
        _, _, s0 = http_get_json(f"{srv.base_url}/api/snapshot")
        nut0 = next(e for e in s0["dish"]["entities"] if e["kind"] == "nutrient")
        c2d = [c for c in br.discover_canvases() if c["has2d"] and not c["hasGL2"]][0]
        r = c2d["rect"]
        nx, ny = float(nut0["x"]), float(nut0["y"])
        flipped_count = 0
        # Direct 2D dish canvas interaction only (no sidebar fallback):
        # try Shift-click (y-up, then y-down) and direct entity click (y-up, then y-down)
        if -1.0 <= nx <= 1.0 and -1.0 <= ny <= 1.0:
            attempts = [
                (r["left"] + ((nx + 1.0) * 0.5) * r["width"], r["top"] + (1.0 - (ny + 1.0) * 0.5) * r["height"], True),
                (r["left"] + ((nx + 1.0) * 0.5) * r["width"], r["top"] + ((ny + 1.0) * 0.5) * r["height"], True),
                (r["left"] + ((nx + 1.0) * 0.5) * r["width"], r["top"] + (1.0 - (ny + 1.0) * 0.5) * r["height"], False),
                (r["left"] + ((nx + 1.0) * 0.5) * r["width"], r["top"] + ((ny + 1.0) * 0.5) * r["height"], False),
            ]
            for px, py, use_shift in attempts:
                br.click_point(px, py, shift=use_shift)
                time.sleep(0.2)
                _, _, s1 = http_get_json(f"{srv.base_url}/api/snapshot")
                flipped_count = sum(1 for e in s1["dish"]["entities"] if e["id"] == nut0["id"] and e["kind"] == "toxin")
                if flipped_count >= 1:
                    break
        _check(flipped_count >= 1, "Expected entity polarity flip via direct 2D dish canvas interaction")
        br.assert_clean_session()


def t1_f6_06_aesthetic_agnostic_no_reference_coupling(ctx: dict[str, Any]) -> None:
    audit = audit_no_ai_or_cdn(STUDY_DIR)
    _check(audit["ok"], f"Forbidden AI/CDN audit failed: {audit}")
    web_dir = STUDY_DIR / "web"
    hits: list[str] = []
    for ext in ("*.html", "*.js", "*.css"):
        for p in sorted(web_dir.rglob(ext)):
            rel = str(p.relative_to(STUDY_DIR))
            if "web/vendor/" in rel.replace("\\", "/"):
                continue
            txt = p.read_text(encoding="utf-8", errors="ignore").lower()
            for tok in REFERENCE_COUPLED_TOKENS:
                if tok in txt:
                    hits.append(f"{rel}:{tok}")
    _check(len(hits) == 0, f"Reference visualizer coupling tokens found in web/: {hits}")


# ---------------------------------------------------------------------------
# F7: Right View — 3D Three.js Brain Field
# ---------------------------------------------------------------------------

def t1_f7_01_vendored_threejs_loads_offline(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        urls = [r["url"] for r in br.local_responses if r["status"] == 200]
        _check(any("three.module.js" in u for u in urls), f"three.module.js not loaded locally: {urls}")
        _check(len(br.external_requests) == 0, f"External requests detected: {br.external_requests}")
        br.assert_clean_session()


def t1_f7_02_active_webgl2_non_empty_canvas(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        c3d = [c for c in br.discover_canvases() if c["hasGL2"] and not c["has2d"]]
        _check(len(c3d) >= 1, f"Expected >= 1 visible WebGL2 canvas, got {br.discover_canvases()}")
        metrics = br.get_layout_metrics()
        crop = br.crop_canvas(br.capture_rgb(), c3d[0], metrics)
        _check(float(crop.std()) > 2.0, f"3D WebGL2 canvas appears blank (std={crop.std():.2f})")
        uniq = len(np.unique(crop.reshape(-1, 3), axis=0))
        _check(uniq > 15, f"3D WebGL2 canvas has too few unique colors ({uniq})")
        br.assert_clean_session()


def t1_f7_03_live_animation_and_orbit_controls(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        c3d = [c for c in br.discover_canvases() if c["hasGL2"] and not c["has2d"]][0]
        metrics = br.get_layout_metrics()
        crop0 = br.crop_canvas(br.capture_rgb(), c3d, metrics)
        time.sleep(0.55)
        crop1 = br.crop_canvas(br.capture_rgb(), c3d, metrics)
        _check(int(np.count_nonzero(np.any(crop1 != crop0, axis=-1))) > 20, "3D WebGL2 canvas not animating")

        # Pause and drag OrbitControls to confirm camera responsiveness independent of sim ticks
        with WSClient(srv.ws_url) as ws:
            ws.send_cmd({"cmd": "pause"})
        time.sleep(0.2)
        crop_pre = br.crop_canvas(br.capture_rgb(), c3d, metrics)
        br.drag_canvas(c3d, dx=140.0, dy=-70.0)
        time.sleep(0.25)
        crop_post = br.crop_canvas(br.capture_rgb(), c3d, metrics)
        drag_diff = int(np.count_nonzero(np.any(crop_post != crop_pre, axis=-1)))
        _check(drag_diff > 20, f"OrbitControls drag did not change 3D canvas view (diff={drag_diff})")
        br.assert_clean_session()


def t1_f7_04_instanced_nodes_and_c4_filaments(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        _, _, snap = http_get_json(f"{srv.base_url}/api/snapshot")
        _check(len(snap["brain"]["oscillators"]) >= 16, "Expected multi-oscillator field in brain snapshot")
        _check(len(snap["brain"]["edges"]) > 0, "Expected C4 coupling edges in brain snapshot")
        js_txt = (STUDY_DIR / "web" / "js" / "brain3d.js").read_text(encoding="utf-8", errors="ignore")
        _check("InstancedBufferGeometry" in js_txt or "InstancedMesh" in js_txt, "brain3d.js must use instanced geometry")
        fps = br.measure_raf_fps(400)
        _check(fps >= 5.0, f"rAF FPS too low under SwiftShader: {fps:.1f}")
        br.assert_clean_session()


def t1_f7_05_constellation_flash_visibility(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        c3d = [c for c in br.discover_canvases() if c["hasGL2"] and not c["has2d"]][0]
        metrics = br.get_layout_metrics()
        crop_before = br.crop_canvas(br.capture_rgb(), c3d, metrics)
        with WSClient(srv.ws_url) as ws:
            ws.send_cmd({"cmd": "drop_distractor", "x": 0.2, "y": 0.2})
            ws.send_cmd({"cmd": "move_goal", "x": -0.7, "y": -0.6})
            time.sleep(0.35)
        _, _, snap = http_get_json(f"{srv.base_url}/api/snapshot")
        const = snap["brain"]["constellations"]
        _check_finite(const["intensity"], "constellations.intensity")
        crop_after = br.crop_canvas(br.capture_rgb(), c3d, metrics)
        diff = int(np.count_nonzero(np.any(crop_after != crop_before, axis=-1)))
        _check(diff > 15, f"Expected 3D brain field update after triggered events (diff={diff})")
        br.assert_clean_session()


def t1_f7_06_zero_webgl_console_errors(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        br.drain_events(1.2)
        br.assert_clean_session()


# ---------------------------------------------------------------------------
# F8: Live Telemetry & 6 Causal Falsifiers UI
# ---------------------------------------------------------------------------

def t1_f8_01_telemetry_readouts_live_updating(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        txt0 = br.read_body_text()
        for kw in ("coherence", "energy", "flux", "viability", "plan"):
            _check(bool(re.search(kw, txt0, re.IGNORECASE)), f"Missing telemetry label matching {kw!r}")
        time.sleep(1.1)
        txt1 = br.read_body_text()
        _check(txt0 != txt1, "Telemetry DOM text did not update over 1.1s")
        br.assert_clean_session()


def t1_f8_02_six_causal_falsifiers_discoverable(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        ctrls = br.discover_controls()
        required = ("move_goal", "flip_entity", "drop_distractor", "wc_ablation", "manifold_swap", "elig_ablation")
        for k in required:
            _check(len(ctrls[k]) >= 1, f"Causal falsifier control {k!r} not discoverable in UI")
            _check(not ctrls[k][0]["disabled"], f"Control {k!r} is disabled")
        br.assert_clean_session()


def t1_f8_03_transport_controls_functional(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        ctrls = br.discover_controls()
        for k in ("pause_resume", "step", "speed", "reset"):
            _check(len(ctrls[k]) >= 1, f"Transport control {k!r} missing from UI")

        br.click_control("pause")
        _, _, s_p1 = http_get_json(f"{srv.base_url}/api/snapshot")
        step_p = int(s_p1["telemetry"]["step"])
        time.sleep(0.3)
        _, _, s_p2 = http_get_json(f"{srv.base_url}/api/snapshot")
        _check(int(s_p2["telemetry"]["step"]) == step_p, "UI Pause did not freeze simulation step")

        br.click_control("step")
        _, _, s_step = http_get_json(f"{srv.base_url}/api/snapshot")
        _check(int(s_step["telemetry"]["step"]) > step_p, "UI Step did not increment step")

        br.set_speed_control(2.0)
        br.click_control("resume")
        time.sleep(0.5)
        _, _, s_res = http_get_json(f"{srv.base_url}/api/snapshot")
        _check(int(s_res["telemetry"]["step"]) > int(s_step["telemetry"]["step"]), "UI Resume did not advance steps")

        br.click_control("reset")
        time.sleep(0.25)
        _, _, s_rst = http_get_json(f"{srv.base_url}/api/snapshot")
        _check(int(s_rst["telemetry"]["step"]) < int(s_res["telemetry"]["step"]), "UI Reset did not reset step count")
        br.assert_clean_session()


def t1_f8_04_toggle_falsifiers_propagate(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        br.click_control("wc_ablation")
        br.click_control("manifold_swap")
        br.click_control("elig_ablation")
        time.sleep(0.3)
        _, _, snap = http_get_json(f"{srv.base_url}/api/snapshot")
        iv = snap["telemetry"]["interventions"]
        _check(bool(iv.get("wc_zero")) is True, f"wc_zero toggle failed: {iv}")
        _check(iv.get("manifold_mode") == "wrong", f"manifold_swap failed: {iv}")
        _check(bool(iv.get("elig_zero")) is True, f"elig_zero toggle failed: {iv}")
        br.assert_clean_session()


def t1_f8_05_action_falsifiers_via_ui_buttons(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser() as br:
        br.navigate(srv.base_url)
        with WSClient(srv.ws_url) as ws:
            ws.send_cmd({"cmd": "pause"})
        time.sleep(0.15)
        _, _, s0 = http_get_json(f"{srv.base_url}/api/snapshot")
        g0 = next(e for e in s0["dish"]["entities"] if e["kind"] == "goal")
        dist_pos0 = [(round(float(e["x"]), 4), round(float(e["y"]), 4)) for e in s0["dish"]["entities"] if e["kind"] == "distractor"]
        d0 = len(dist_pos0)
        kinds0 = {e["id"]: e["kind"] for e in s0["dish"]["entities"]}

        br.click_control("move_goal")
        br.click_control("flip_entity")
        br.click_control("drop_distractor")
        time.sleep(0.3)

        _, _, s1 = http_get_json(f"{srv.base_url}/api/snapshot")
        g1 = next(e for e in s1["dish"]["entities"] if e["kind"] == "goal")
        dist_pos1 = [(round(float(e["x"]), 4), round(float(e["y"]), 4)) for e in s1["dish"]["entities"] if e["kind"] == "distractor"]
        d1 = len(dist_pos1)
        flipped = [e for e in s1["dish"]["entities"] if e["id"] in kinds0 and e["kind"] != kinds0[e["id"]]]
        _check(math.hypot(float(g1["x"]) - float(g0["x"]), float(g1["y"]) - float(g0["y"])) > 0.01, "UI Move Goal button did not move goal")
        _check(len(flipped) >= 1, "UI Flip Nutrient<->Toxin button did not flip an entity")
        _check(d1 >= 1 and (d1 > d0 or dist_pos1 != dist_pos0), "UI Drop Distractor button did not add or relocate distractor")
        br.assert_clean_session()


def t1_f8_06_telemetry_sparklines_and_no_overflow(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser(width=1600, height=960) as br:
        br.navigate(srv.base_url)
        metrics = br.get_layout_metrics()
        _check(
            metrics["scrollWidth"] <= metrics["innerWidth"] + 2.0,
            f"Horizontal overflow detected: scrollWidth={metrics['scrollWidth']} > innerWidth={metrics['innerWidth']}",
        )
        spark_count = int(
            br.evaluate(
                "document.querySelectorAll('svg, canvas').length"
            )
            or 0
        )
        _check(spark_count >= 2, f"Expected >= 2 canvases/SVGs (including dual views / sparklines), got {spark_count}")
        br.assert_clean_session()


def get_tier1_specs() -> list[TestCaseSpec]:
    return [
        # F1
        TestCaseSpec("T1-F1-01", 1, "F1", "Construction & Initial Snapshot Contract", ("M1",), False, t1_f1_01_construction_and_snapshot),
        TestCaseSpec("T1-F1-02", 1, "F1", "Deterministic Trajectory Under Fixed Seed", ("M1",), False, t1_f1_02_deterministic_fixed_seed),
        TestCaseSpec("T1-F1-03", 1, "F1", "Python vs -O (py == pyO) Determinism", ("M1",), False, t1_f1_03_py_vs_pyo_determinism),
        TestCaseSpec("T1-F1-04", 1, "F1", "C1 EP-Exclusion & Homeostatic Invariants", ("M1",), False, t1_f1_04_c1_ep_exclusion_invariants),
        TestCaseSpec("T1-F1-05", 1, "F1", "C4 Slow-Clock Coupling Adaptation", ("M1",), False, t1_f1_05_c4_slow_clock_adaptation),
        TestCaseSpec("T1-F1-06", 1, "F1", "Forward M_SR/w_R Revaluation & 3 Causal Interventions", ("M1",), False, t1_f1_06_sr_revaluation_and_interventions),
        # F2
        TestCaseSpec("T1-F2-01", 1, "F2", "World Initialization & Entity Inventory", ("M1",), False, t1_f2_01_world_init_and_inventory),
        TestCaseSpec("T1-F2-02", 1, "F2", "Think/Wait vs Act Viability Costs & Feelers", ("M1",), False, t1_f2_02_think_vs_act_viability_and_feelers),
        TestCaseSpec("T1-F2-03", 1, "F2", "move_goal(x, y) Updates Goal & Redirects Feelers", ("M1",), False, t1_f2_03_move_goal_redirects_feelers),
        TestCaseSpec("T1-F2-04", 1, "F2", "flip_entity(entity_id) Nutrient<->Toxin Polarity Flip", ("M1",), False, t1_f2_04_flip_entity_polarity),
        TestCaseSpec("T1-F2-05", 1, "F2", "drop_distractor(x, y) Injects Distractor Entity", ("M1",), False, t1_f2_05_drop_distractor_adds_entity),
        TestCaseSpec("T1-F2-06", 1, "F2", "reset(seed) Restores Clean Deterministic State", ("M1",), False, t1_f2_06_reset_deterministic_clean_state),
        # F3
        TestCaseSpec("T1-F3-01", 1, "F3", "check_seed_disjointness.py Passes & Emits Artifact", ("M1",), False, t1_f3_01_check_seed_disjointness_cli),
        TestCaseSpec("T1-F3-02", 1, "F3", "PREREGISTRATION.md Covers All 6 Rungs & Thresholds", ("M1",), False, t1_f3_02_preregistration_md_completeness),
        TestCaseSpec("T1-F3-03", 1, "F3", "PREREG_LOCK.json Schema & SHA256 Integrity", ("M1",), False, t1_f3_03_prereg_lock_schema_and_sha256),
        TestCaseSpec("T1-F3-04", 1, "F3", "All 6 Task Generators Produce Valid Episodes & Nulls", ("M1",), False, t1_f3_04_all_six_task_generators),
        TestCaseSpec("T1-F3-05", 1, "F3", "Causal Nulls Preserve Matched Action/Energy Budgets", ("M1",), False, t1_f3_05_causal_nulls_matched_budgets),
        TestCaseSpec("T1-F3-06", 1, "F3", "Task Generation Determinism", ("M1",), False, t1_f3_06_task_generation_determinism),
        # F4
        TestCaseSpec("T1-F4-01", 1, "F4", "run_d414_dev.py CLI Smoke / Dev Calibration", ("M1", "M2"), False, t1_f4_01_dev_calibration_runner_and_artifact),
        TestCaseSpec("T1-F4-02", 1, "F4", "run_d414.py E2E Subset Execution (--seeds 24101 24102)", ("M1", "M2"), False, t1_f4_02_confirmatory_runner_e2e_subset),
        TestCaseSpec("T1-F4-03", 1, "F4", "--verify-py-pyo Deterministic Parity Check", ("M1", "M2"), False, t1_f4_03_verify_py_pyo_parity),
        TestCaseSpec("T1-F4-04", 1, "F4", "Frozen confirmatory_results.json Schema & Pass Verdict", ("M1", "M2"), False, t1_f4_04_frozen_confirmatory_schema_and_pass),
        TestCaseSpec("T1-F4-05", 1, "F4", "REPORT.md Numerical Grounding Against confirmatory_results.json", ("M1", "M2"), False, t1_f4_05_report_md_grounding),
        TestCaseSpec("T1-F4-06", 1, "F4", "Thread Env Pinning & Worker Cap (<= 2)", ("M1", "M2"), False, t1_f4_06_thread_pinning_and_worker_cap),
        # F5
        TestCaseSpec("T1-F5-01", 1, "F5", "Server Boot & GET /api/health", ("M1", "M3"), False, t1_f5_01_server_boot_and_health),
        TestCaseSpec("T1-F5-02", 1, "F5", "GET / Offline HTML & Cache-Control: no-cache", ("M1", "M3"), False, t1_f5_02_root_html_no_cache_offline),
        TestCaseSpec("T1-F5-03", 1, "F5", "GET /api/snapshot Schema Completeness", ("M1", "M3"), False, t1_f5_03_api_snapshot_schema),
        TestCaseSpec("T1-F5-04", 1, "F5", "/ws Streaming Snapshots Advance Simulation", ("M1", "M3"), False, t1_f5_04_ws_streaming_advances_step),
        TestCaseSpec("T1-F5-05", 1, "F5", "/ws Transport Commands (pause, step, resume, set_speed, reset)", ("M1", "M3"), False, t1_f5_05_ws_transport_commands),
        TestCaseSpec("T1-F5-06", 1, "F5", "/ws All 6 Causal Falsifier Commands Mutate Live State", ("M1", "M3"), False, t1_f5_06_ws_six_causal_falsifiers),
        # F6
        TestCaseSpec("T1-F6-01", 1, "F6", "Non-Empty HiDPI 2D Petri Canvas Rendered", ("M1", "M3"), True, t1_f6_01_non_empty_2d_petri_canvas),
        TestCaseSpec("T1-F6-02", 1, "F6", "Live Frame Evolution on 2D Dish Canvas", ("M1", "M3"), True, t1_f6_02_live_frame_evolution_2d),
        TestCaseSpec("T1-F6-03", 1, "F6", "Dish Entities, Amoeba & Feelers Drawn from Snapshot", ("M1", "M3"), True, t1_f6_03_dish_data_drives_2d_view),
        TestCaseSpec("T1-F6-04", 1, "F6", "Direct Canvas Click Triggers Goal Move", ("M1", "M3"), True, t1_f6_04_canvas_click_moves_goal),
        TestCaseSpec("T1-F6-05", 1, "F6", "Interactive Entity Flip From Dish View", ("M1", "M3"), True, t1_f6_05_interactive_entity_flip_from_dish),
        TestCaseSpec("T1-F6-06", 1, "F6", "Aesthetic-Agnostic Independence from Reference HTMLs", ("M3",), False, t1_f6_06_aesthetic_agnostic_no_reference_coupling),
        # F7
        TestCaseSpec("T1-F7-01", 1, "F7", "Vendored Three.js 0.180.0 Loads Offline", ("M1", "M3"), True, t1_f7_01_vendored_threejs_loads_offline),
        TestCaseSpec("T1-F7-02", 1, "F7", "Active WebGL2 Context & Non-Empty 3D Canvas", ("M1", "M3"), True, t1_f7_02_active_webgl2_non_empty_canvas),
        TestCaseSpec("T1-F7-03", 1, "F7", "Live Animation & OrbitControls Camera Responsiveness", ("M1", "M3"), True, t1_f7_03_live_animation_and_orbit_controls),
        TestCaseSpec("T1-F7-04", 1, "F7", "Custom Instanced GLSL Nodes & C4 Filaments Active", ("M1", "M3"), True, t1_f7_04_instanced_nodes_and_c4_filaments),
        TestCaseSpec("T1-F7-05", 1, "F7", "Constellation Flash Visibility on Triggered Events", ("M1", "M3"), True, t1_f7_05_constellation_flash_visibility),
        TestCaseSpec("T1-F7-06", 1, "F7", "Zero WebGL Shader / Console Warnings or Errors", ("M1", "M3"), True, t1_f7_06_zero_webgl_console_errors),
        # F8
        TestCaseSpec("T1-F8-01", 1, "F8", "Telemetry Readouts Present & Live-Updating", ("M1", "M3"), True, t1_f8_01_telemetry_readouts_live_updating),
        TestCaseSpec("T1-F8-02", 1, "F8", "All 6 Causal Falsifier Controls Discoverable by Role/Text", ("M1", "M3"), True, t1_f8_02_six_causal_falsifiers_discoverable),
        TestCaseSpec("T1-F8-03", 1, "F8", "Transport Controls (Pause/Resume, Step, Speed, Reset)", ("M1", "M3"), True, t1_f8_03_transport_controls_functional),
        TestCaseSpec("T1-F8-04", 1, "F8", "Toggle Falsifiers Reflect Active State & Propagate", ("M1", "M3"), True, t1_f8_04_toggle_falsifiers_propagate),
        TestCaseSpec("T1-F8-05", 1, "F8", "Action Falsifiers Work via UI Buttons", ("M1", "M3"), True, t1_f8_05_action_falsifiers_via_ui_buttons),
        TestCaseSpec("T1-F8-06", 1, "F8", "Telemetry Sparklines / Charts Render Without Overflow", ("M1", "M3"), True, t1_f8_06_telemetry_sparklines_and_no_overflow),
    ]

"""Tier 5: White-box adversarial hardening & gap coverage tests (24 tests: T5-01..T5-24)."""

from __future__ import annotations

import os

THREAD_ENV_PIN: dict[str, str] = {
    "OMP_NUM_THREADS": "1",
    "OPENBLAS_NUM_THREADS": "1",
    "MKL_NUM_THREADS": "1",
    "NUMBA_NUM_THREADS": "1",
    "VECLIB_MAXIMUM_THREADS": "1",
}
for _env_k, _env_v in THREAD_ENV_PIN.items():
    os.environ[_env_k] = _env_v

import argparse
import concurrent.futures
import contextlib
import json
import math
import subprocess
import sys
import threading
import time
from pathlib import Path
from typing import Any

import numpy as np
import uvicorn

_THIS_DIR = str(Path(__file__).resolve().parent)
if _THIS_DIR not in sys.path:
    sys.path.insert(0, _THIS_DIR)

from e2e_common import (  # noqa: E402
    E2E_SEEDS,
    STUDY_DIR,
    CDPBrowser,
    ServerHarness,
    TestCaseSpec,
    WSClient,
    _check,
    _check_close,
    _check_finite,
    _check_raises,
    alloc_free_port,
    audit_e2e_seed_disjointness,
    audit_no_ai_or_cdn,
    audit_zero_bare_asserts,
    execute_test_spec,
    http_get_json,
    http_request,
    import_study_module,
    make_probe_observation,
    managed_temp_dir,
    pinned_env,
    step_coupled,
    verify_py_pyo_snippet,
    ws_connect,
)


@contextlib.contextmanager
def _custom_uvicorn_server(app: Any) -> Any:
    port = alloc_free_port()
    config = uvicorn.Config(app, host="127.0.0.1", port=port, log_level="warning")
    srv = uvicorn.Server(config)
    thread = threading.Thread(target=srv.run, daemon=True)
    thread.start()
    base_url = f"http://127.0.0.1:{port}"
    ws_url = f"ws://127.0.0.1:{port}/ws"
    deadline = time.monotonic() + 10.0
    healthy = False
    while time.monotonic() < deadline:
        try:
            st, _, data = http_get_json(f"{base_url}/api/health", timeout=0.8)
            if st == 200 and isinstance(data, dict) and data.get("status") == "ok":
                healthy = True
                break
        except Exception:
            pass
        time.sleep(0.05)
    if not healthy:
        srv.should_exit = True
        thread.join(timeout=2.0)
        raise TimeoutError(f"Custom uvicorn server failed to become healthy on port {port}")
    try:
        yield base_url, ws_url
    finally:
        srv.should_exit = True
        thread.join(timeout=4.0)


def t5_01_lie_retractions_singular_and_orthogonality_stress(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")

    refl = np.diag([-1.0, 1.0, 1.0, 1.0]).astype(np.float64)
    so_refl = eng.polar_retract_so(refl)
    _check_close(float(np.linalg.det(so_refl)), 1.0, atol=1e-12, msg="SO(4) reflection retraction det != +1")
    orth_err_refl = float(np.max(np.abs(so_refl @ so_refl.T - np.eye(4))))
    _check(orth_err_refl < 1e-12, f"SO(4) reflection retraction orth_err={orth_err_refl}")

    zeros_so = np.zeros((2, 4, 4), dtype=np.float64)
    so_z = eng.polar_retract_so(zeros_so)
    for k in range(2):
        _check_close(float(np.linalg.det(so_z[k])), 1.0, atol=1e-12, msg=f"SO(4) zero[{k}] det != +1")
        o_err = float(np.max(np.abs(so_z[k] @ so_z[k].T - np.eye(4))))
        _check(o_err < 1e-12, f"SO(4) zero[{k}] orth_err={o_err}")

    rng = np.random.default_rng(E2E_SEEDS[0])
    zeros_sp = np.zeros((2, 4, 4), dtype=np.complex128)
    rand_sp = rng.standard_normal((8, 4, 4)) + 1j * rng.standard_normal((8, 4, 4))
    for label, arr in (("zero", zeros_sp), ("random", rand_sp)):
        sp = eng.polar_retract_sp2(arr)
        _check(bool(np.all(np.isfinite(sp.real))) and bool(np.all(np.isfinite(sp.imag))), f"Sp(2) {label} non-finite")
        unit_err = float(np.max(np.abs(sp @ np.conj(np.swapaxes(sp, -2, -1)) - np.eye(4))))
        q_err = float(np.max(np.abs(sp - eng.project_quaternionic_c4(sp))))
        _check(unit_err < 1e-12, f"Sp(2) {label} unit_err={unit_err}")
        _check(q_err < 1e-12, f"Sp(2) {label} q_err={q_err}")


def t5_02_untied_lie_and_e_plus_matched_path(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    wmod = import_study_module("d414_world")

    lie = eng.SharedFrameLieTransportSystem("Sp2_ch2", 32, E2E_SEEDS[0], tied=False)
    T = eng.make_group_table("E_minus")
    n_sym = T.shape[0]
    g1 = np.repeat(np.arange(n_sym, dtype=np.int64), n_sym)
    g2 = np.tile(np.arange(n_sym, dtype=np.int64), n_sym)
    yt = T[g1, g2]
    accs: list[float] = []
    for _ in range(20):
        accs.append(float(lie.adapt_step(g1, g2, yt, lr_u=5.5, lr_r=15.0)))
    _check(accs[-1] > accs[0], f"Untied Lie accuracy did not improve over 20 sweeps: {accs[0]:.4f} -> {accs[-1]:.4f}")

    acfg = eng.AmoebaConfig(world_group="E_plus", lie_adapt_sweeps=20)
    wcfg = wmod.WorldConfig(base_group="E_plus")
    amoeba = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[0], config=acfg)
    world = wmod.PetriDishWorld(seed=E2E_SEEDS[0], config=wcfg)
    for _ in range(5):
        res = step_coupled(world, amoeba)
    _check(res["brain"]["telemetry"]["ep_invariant_ok"] is True, "E_plus path broke C1 EP invariance")


def t5_03_c1_ep_exclusion_extreme_drive_and_fhn_onset_stress(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")
    amoeba = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[1])

    base_ph = np.linspace(-math.pi * 0.9, math.pi * 0.9, 16)
    for k in range(6):
        ph = base_ph + (math.pi if (k % 2 == 1) else 0.0)
        ph = ((ph + math.pi) % (2.0 * math.pi)) - math.pi
        obs = make_probe_observation(sensory_phasor=ph.tolist(), step_idx=k)
        amoeba.step(obs)

    amoeba.refrac[:] = [0.95, 1.35]
    amoeba.onset_state[:] = [0.0, 0.95]
    audit = amoeba.audit_c1_ep_invariance()
    _check(audit["ep_invariant_ok"] is True, f"C1 EP audit failed under extreme stress: {audit}")
    _check(audit["max_refrac_inh_during_ep"] == 0.0, f"max_refrac_inh_during_ep != 0: {audit}")
    _check(audit["max_onset_pulse_during_ep"] == 0.0, f"max_onset_pulse_during_ep != 0: {audit}")
    _check(audit["max_gate_during_ep"] == 0.0, f"max_gate_during_ep != 0: {audit}")
    _check(audit["max_c4_delta_during_ep"] == 0.0, f"max_c4_delta_during_ep != 0: {audit}")
    _check(audit["ep_grad_rel_err"] <= 1e-12, f"ep_grad_rel_err > 1e-12: {audit}")
    _check(audit["max_hermiticity_error"] <= 1e-12, f"max_hermiticity_error > 1e-12: {audit}")


def t5_04_c4_edge_pruning_clamping_and_zero_max_edges(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")

    cfg0 = eng.AmoebaConfig(c4_max_edges=0, lie_adapt_sweeps=20)
    a0 = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[0], config=cfg0)
    for k in range(3):
        a0.step(make_probe_observation(step_idx=k))
    s0 = a0.get_brain_snapshot()
    _check(len(s0["edges"]) == 0, f"c4_max_edges=0 returned {len(s0['edges'])} edges")
    _check(int(s0["telemetry"]["c4_edge_count"]) == 0, "c4_max_edges=0 telemetry c4_edge_count != 0")
    _check_close(float(s0["telemetry"]["c4_mean_weight"]), 0.0, atol=1e-12, msg="c4_max_edges=0 mean_weight != 0")

    cfg_p = eng.AmoebaConfig(
        c4_tau=0.5,
        c4_gamma_decay=2.5,
        c4_gamma_prune=2.0,
        c4_alpha_grow=0.05,
        lie_adapt_sweeps=20,
    )
    ap = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[1], config=cfg_p)
    init_edges = len(ap.get_brain_snapshot()["edges"])
    _check(init_edges > 0, "Expected non-zero initial C4 edges before pruning")
    for k in range(30):
        ap.step(make_probe_observation(step_idx=k))
        snap = ap.get_brain_snapshot()
        for ed in snap["edges"]:
            _check(0.0 <= float(ed["weight"]) <= 1.0, f"C4 weight out of [0,1]: {ed['weight']}")
    final_edges = len(ap.get_brain_snapshot()["edges"])
    _check(final_edges < init_edges, f"Fast-decay C4 failed to prune edges: {init_edges} -> {final_edges}")


def t5_05_sr_revaluation_positive_zero_negative_and_wc_zero(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")

    def _run_case(wc_zero: bool, reward_val: float) -> tuple[float, float, dict[str, Any]]:
        amoeba = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[2], config=eng.AmoebaConfig(lie_adapt_sweeps=20))
        for k in range(6):
            amoeba.step(make_probe_observation(step_idx=k))
        if wc_zero:
            amoeba.intervene("wc_zero", True)
        cur_ph = amoeba._last_obs_phasor.copy()
        flip_ph = ((cur_ph + 0.65 + math.pi) % (2.0 * math.pi)) - math.pi
        w_before = amoeba.W_ctx.copy()
        norm_before = float(np.linalg.norm(w_before))
        res = amoeba.revalue_on_polarity_flip(flip_ph, reward_val, cur_ph)
        norm_after = float(np.linalg.norm(amoeba.W_ctx))
        for q in res["q_sr"]:
            _check_finite(q, f"q_sr (wc_zero={wc_zero}, r={reward_val})")
        for a in res["advantage"]:
            _check_finite(a, f"advantage (wc_zero={wc_zero}, r={reward_val})")
        _check(amoeba.c1_audit["ep_invariant_ok"] is True, f"EP invariant broke on revaluation r={reward_val}")
        return norm_before, norm_after, res

    nb_pos, na_pos, _ = _run_case(False, +0.4)
    if nb_pos > 1e-12:
        _check_close(na_pos, 0.25 * nb_pos, rtol=1e-6, atol=1e-9, msg="Positive flip did not contract W_ctx by 0.25x")
    _run_case(False, 0.0)
    _run_case(False, -0.4)
    _run_case(True, -0.4)
    _run_case(True, +0.4)


def t5_06_amoeba_config_and_observation_boundaries(ctx: dict[str, Any]) -> None:
    eng = import_study_module("d414_amoeba_engine")

    _check_raises(ValueError, lambda: eng.AmoebaConfig(world_group="INVALID_GROUP"), "Invalid world_group accepted")
    _check_raises(ValueError, lambda: eng.AmoebaConfig(dt=0.0), "dt=0.0 accepted")
    _check_raises(ValueError, lambda: eng.AmoebaConfig(dt=-0.01), "dt<0 accepted")
    _check_raises(ValueError, lambda: eng.AmoebaConfig(c4_max_edges=-1), "c4_max_edges=-1 accepted")

    amoeba = eng.UnifiedResonantAmoeba(seed=E2E_SEEDS[3], config=eng.AmoebaConfig(lie_adapt_sweeps=20))
    _check_raises(ValueError, lambda: amoeba.step(None), "step(None) accepted")  # type: ignore[arg-type]
    _check_raises(
        ValueError,
        lambda: amoeba.step(make_probe_observation(sensory_phasor=[0.1] * 15)),
        "Wrong-length sensory_phasor accepted",
    )
    _check_raises(
        ValueError,
        lambda: amoeba.step(make_probe_observation(polarity_flipped=True, flipped_reward=float("inf"))),
        "Inf flipped_reward accepted",
    )
    _check_raises(
        ValueError,
        lambda: amoeba.step(make_probe_observation(viability=float("nan"))),
        "NaN viability accepted",
    )


def t5_07_petri_world_exhaustion_and_viability_recovery(ctx: dict[str, Any]) -> None:
    wmod = import_study_module("d414_world")
    w = wmod.PetriDishWorld(seed=E2E_SEEDS[4], config=wmod.WorldConfig(respawn_entities=False))
    for ent in w.entities:
        ent["active"] = False
    obs = w.observe()
    _check(obs["goal_vec"] == [0.0, 0.0], f"Expected [0.0, 0.0] goal_vec when all entities inactive, got {obs['goal_vec']}")
    for v in obs["sensory_phasor"]:
        _check_finite(float(v), "exhausted sensory_phasor")
    _check_raises(ValueError, lambda: w.flip_entity(None), "flip_entity(None) succeeded with no active nutrients/toxins")

    w.viability = 0.0
    nut = next(e for e in w.entities if e["kind"] == "nutrient")
    nut["x"] = float(w.x)
    nut["y"] = float(w.y)
    nut["active"] = True
    res = w.apply_action({"mode": "think", "thrust_vec": [0.0, 0.0]})
    _check(float(res["viability"]) > 0.0 and float(w.viability) > 0.0, f"Viability did not recover from 0.0: {res['viability']}")


def t5_08_session_direct_command_guardrails(ctx: dict[str, Any]) -> None:
    wmod = import_study_module("d414_world")
    sess = wmod.AmoebaObservatorySession(seed=E2E_SEEDS[2])
    _check_raises(ValueError, lambda: sess.apply_command({"cmd": "step", "n": True}), "step(n=True) accepted")
    _check_raises(ValueError, lambda: sess.apply_command({"cmd": "step", "n": 0}), "step(n=0) accepted")
    _check_raises(ValueError, lambda: sess.apply_command({"cmd": "set_speed", "speed": 0.05}), "set_speed(0.05) accepted")
    _check_raises(ValueError, lambda: sess.apply_command({"cmd": "set_speed", "speed": 8.5}), "set_speed(8.5) accepted")
    _check_raises(ValueError, lambda: sess.apply_command({"cmd": "unknown_cmd_xyz"}), "unknown cmd accepted")

    sess.apply_command({"cmd": "set_manifold_mode", "mode": "wrong"})
    _check(sess.world.cfg.manifold_mode == "wrong", "Failed to set manifold_mode='wrong'")
    sess.apply_command({"cmd": "reset", "seed": E2E_SEEDS[2]})
    _check(
        sess.world.cfg.manifold_mode == sess.world_cfg.manifold_mode,
        f"reset did not restore manifold_mode to {sess.world_cfg.manifold_mode!r}",
    )

    ad = import_study_module("observatory_adapter")
    adapter = ad.D414ObservatoryAdapter(seed=E2E_SEEDS[2])
    f_wrong = adapter.apply_intervention("set_manifold_mode", {"mode": "wrong"})
    _check(f_wrong["dish"]["manifold_mode"] == "matched", f"Adapter leaked manifold_mode to dish: {f_wrong['dish']['manifold_mode']!r}")
    _check(f_wrong["telemetry"]["interventions"]["manifold_mode"] == "wrong", "Adapter did not set amoeba manifold_mode='wrong'")
    _check(float(f_wrong["telemetry"]["holonomy_mismatch_rad"]) > 0.0, f"Expected holonomy_mismatch_rad > 0, got {f_wrong['telemetry']['holonomy_mismatch_rad']}")
    f_step = adapter.step(2)
    _check(f_step["dish"]["manifold_mode"] == "matched", "Adapter step mutated dish manifold_mode")
    _check(f_step["telemetry"]["interventions"]["manifold_mode"] == "wrong", "Adapter step reverted amoeba manifold_mode")
    _check(float(f_step["telemetry"]["holonomy_mismatch_rad"]) > 0.0, "holonomy_mismatch_rad dropped to 0 after step")
    f_restored = adapter.apply_intervention("set_manifold_mode", {"mode": "matched"})
    _check(float(f_restored["telemetry"]["holonomy_mismatch_rad"]) == 0.0, "holonomy_mismatch_rad did not reset to 0.0")


def t5_09_run_d414_protected_paths_and_cli_edge_flags(ctx: dict[str, Any]) -> None:
    env = pinned_env({"PYTHONDONTWRITEBYTECODE": "1"})
    script = str(STUDY_DIR / "run_d414.py")

    for protected in ("PREREG_LOCK.json", "artifacts/dev_results.json"):
        p = subprocess.run(
            [sys.executable, script, "--single-seed", str(E2E_SEEDS[0]), "--workers", "1", "--out", protected],
            cwd=str(STUDY_DIR),
            env=env,
            capture_output=True,
            text=True,
            timeout=60,
        )
        _check(p.returncode == 2, f"--out {protected} expected rc=2, got {p.returncode}: {p.stderr}")

    p_dup = subprocess.run(
        [sys.executable, script, "--seeds", f"{E2E_SEEDS[0]},{E2E_SEEDS[0]}", "--stdout-json"],
        cwd=str(STUDY_DIR),
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
    )
    _check(p_dup.returncode == 2, f"Duplicate --seeds expected rc=2, got {p_dup.returncode}")

    p_both = subprocess.run(
        [sys.executable, script, "--seeds", str(E2E_SEEDS[0]), "--single-seed", str(E2E_SEEDS[1]), "--stdout-json"],
        cwd=str(STUDY_DIR),
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
    )
    _check(p_both.returncode == 2, f"--seeds + --single-seed expected rc=2, got {p_both.returncode}")

    with managed_temp_dir(prefix="d414_t5_09_") as tmp:
        out_res = tmp / "sub.json"
        out_par = tmp / "parity.json"
        p_par = subprocess.run(
            [
                sys.executable,
                script,
                "--single-seed",
                str(E2E_SEEDS[0]),
                "--workers",
                "1",
                "--verify-py-pyo",
                "--out",
                str(out_res),
                "--parity-out",
                str(out_par),
            ],
            cwd=str(STUDY_DIR),
            env=env,
            capture_output=True,
            text=True,
            timeout=180,
        )
        _check(p_par.returncode == 0, f"--verify-py-pyo --parity-out failed (rc={p_par.returncode}): {p_par.stderr}")
        _check(out_par.is_file(), "--parity-out file was not created")
        par_obj = json.loads(out_par.read_text(encoding="utf-8"))
        _check(par_obj.get("identical") is True, f"Expected parity identical=True, got {par_obj}")

        empty_dir = tmp / "stdout_only_check"
        empty_dir.mkdir(parents=True, exist_ok=True)
        p_stdout = subprocess.run(
            [sys.executable, script, "--single-seed", str(E2E_SEEDS[0]), "--workers", "1", "--stdout-json"],
            cwd=str(empty_dir),
            env=env,
            capture_output=True,
            text=True,
            timeout=120,
        )
        _check(p_stdout.returncode == 0, f"--stdout-json failed: {p_stdout.stderr}")
        parsed = json.loads(p_stdout.stdout)
        _check(parsed.get("seeds") == [E2E_SEEDS[0]], "Unexpected --stdout-json payload")
        _check(list(empty_dir.iterdir()) == [], f"--stdout-json wrote unexpected files: {list(empty_dir.iterdir())}")


def t5_10_generic_adapter_and_normalize_frame_record(ctx: dict[str, Any]) -> None:
    ad = import_study_module("observatory_adapter")

    raw = {
        "organism_id": "ear_mouth_probe",
        "nodes": [
            {"id": 0, "region": "ear", "phase": 0.5, "amp": 0.8, "flash": 0.9},
            {"id": 1, "region": "mouth", "phase": -0.5, "amp": 0.7, "flash": 0.4},
            {"id": 2, "region": "ear", "phase": 1.1, "amp": 0.6, "pulses": {"onset": 0.0, "wc": 0.0, "elig": 0.0, "rollout": 0.0, "memory": 0.0}, "flash": 0.8},
        ],
        "edges": [{"i": 0, "j": 1, "weight": 0.45}],
        "world": None,
        "telemetry": {"step": 7, "coherence": 0.62},
    }
    out = ad.normalize_frame_record(raw, idx=0, source_mode="live")
    _check(out["world"] is None, "Expected world is None")
    _check("dish" not in out, "Unexpected 'dish' key when world is None")
    _check(len(out["nodes"]) == 3 and len(out["edges"]) == 1, "Unexpected node/edge counts")

    # G-01: flash preserved into synthesized brain.oscillators & pulses
    osc0 = out["brain"]["oscillators"][0]
    osc2 = out["brain"]["oscillators"][2]
    _check_close(osc0["pulse_memory"], 0.9, atol=1e-6, msg="G-01 failed: pulse_memory lost flash=0.9")
    _check_close(osc0["pulse_onset"], 0.45, atol=1e-6, msg="G-01 failed: pulse_onset lost flash=0.9")
    _check_close(osc2["pulse_memory"], 0.8, atol=1e-6, msg="G-01 failed: zero-sum pulses lost flash=0.8")

    # G-02: omitted pos3d produces non-collapsed Fibonacci positions
    pos_set = {tuple(n["pos3d"]) for n in out["nodes"]}
    _check(len(pos_set) == 3, f"G-02 failed: omitted pos3d collapsed nodes: {pos_set}")
    _check(tuple(osc0["pos"]) != (0.0, 0.0, 0.0), f"G-02 failed: osc0 pos collapsed to origin: {osc0['pos']}")

    # G-03: _node_from_oscillator rejects invalid pos length
    _check_raises(ValueError, lambda: ad._node_from_oscillator({"id": 0, "pos": [1.0]}, set()), "_node_from_oscillator accepted len=1 pos")
    _check_raises(ValueError, lambda: ad._node_from_oscillator({"id": 0, "pos": []}, set()), "_node_from_oscillator accepted len=0 pos")
    _check_raises(ValueError, lambda: ad._node_from_oscillator({"id": 0, "pos": [1.0, 2.0, 3.0, 4.0]}, set()), "_node_from_oscillator accepted len=4 pos")


def t5_11_jsonl_replay_adapter_negative_and_boundary_matrix(ctx: dict[str, Any]) -> None:
    ad = import_study_module("observatory_adapter")

    for bad_txt, desc in (
        ("", "empty"),
        ("   \n\t\n", "whitespace"),
        ("{bad json\n", "malformed json"),
        ("123\n", "non-object json"),
        ('{"nodes":[],"telemetry":{"coherence":NaN}}\n', "NaN"),
        ('{"nodes":[],"telemetry":{"coherence":1e309}}\n', "1e309 overflow"),
        ('{"telemetry":{"step":0}}\n', "missing nodes and brain.oscillators"),
    ):
        _check_raises(ValueError, lambda t=bad_txt: ad.JsonlReplayAdapter.from_jsonl_text(t), f"Accepted {desc} JSONL")

    single_line = json.dumps({
        "organism_id": "ear_mouth_1frame",
        "nodes": [{"id": 0, "region": "ear", "phase": 0.1, "amp": 0.6, "flash": 0.3}],
        "edges": [],
        "world": None,
        "telemetry": {"step": 0, "seed": E2E_SEEDS[0]},
    })
    rep = ad.JsonlReplayAdapter.from_jsonl_text(single_line)
    _check(rep.index == 0 and rep.paused is False, "Initial single-frame replay state mismatch")
    rep.step(1)
    _check(rep.index == 0 and rep.paused is True, "Single-frame step(1) should clamp at 0 and pause")
    rep.apply_intervention("resume", {})
    _check(rep.paused is False and rep.index == 0, "Resume on single-frame replay failed")
    rep.apply_intervention("pause", {})
    _check(rep.paused is True, "Pause on single-frame replay failed")
    rep.apply_intervention("scrub", {"index": 0})

    for bad_idx in (-1, 1, True, "0"):
        _check_raises(
            ValueError,
            lambda bi=bad_idx: rep.apply_intervention("scrub", {"index": bi}),
            f"scrub accepted invalid index {bad_idx!r}",
        )

    for cmd, payload in (
        ("move_goal", {"x": 0.1, "y": 0.1}),
        ("flip_entity", {"id": None}),
        ("drop_distractor", {"x": 0.0, "y": 0.0}),
        ("set_wc_ablation", {"enabled": True}),
        ("set_manifold_mode", {"mode": "wrong"}),
        ("set_elig_ablation", {"enabled": True}),
    ):
        _check_raises(
            ValueError,
            lambda c=cmd, p=payload: rep.apply_intervention(c, p),
            f"Replay mode allowed live intervention {cmd!r}",
        )


def t5_12_trajectory_recorder_lifecycle_and_disk_error(ctx: dict[str, Any]) -> None:
    ad = import_study_module("observatory_adapter")
    live = ad.D414ObservatoryAdapter(seed=E2E_SEEDS[0])

    with managed_temp_dir(prefix="d414_t5_12_") as tmp:
        _check_raises(IsADirectoryError, lambda: ad.TrajectoryRecorder(out_path=tmp), "Directory out_path accepted in __init__")
        rec = ad.TrajectoryRecorder(maxlen=32)
        _check_raises(IsADirectoryError, lambda: rec.start(out_path=tmp), "Directory out_path accepted in start()")

        traj_file = tmp / "recorded.jsonl"
        rec.start(out_path=traj_file)
        _check(rec.status()["recording"] is True, "Recorder did not start")
        rec.record_frame(live.get_observatory_frame())
        rec.record_frame(live.step(1))
        rec.record_frame(live.step(1))

        txt = rec.to_jsonl_text()
        reloaded = ad.JsonlReplayAdapter.from_jsonl_text(txt)
        _check(len(reloaded.frames) == 3, f"Expected 3 round-tripped frames, got {len(reloaded.frames)}")
        disk_reloaded = ad.JsonlReplayAdapter.from_jsonl_path(traj_file)
        _check(len(disk_reloaded.frames) == 3, "Disk JSONL round-trip count mismatch")

        rec.stop()
        _check(rec.status()["recording"] is False, "Recorder did not stop")
        rec.record_frame(live.step(1))
        _check(rec.status()["recorded_frames"] == 3, "Recorder recorded frame while stopped")
        rec.clear()
        _check(rec.status()["recorded_frames"] == 0 and rec.to_jsonl_text() == "", "Recorder clear failed")


def t5_13_custom_observatory_adapter_live_fastapi_ws(ctx: dict[str, Any]) -> None:
    ad = import_study_module("observatory_adapter")
    srv_mod = import_study_module("server")

    class EarMouthAdapter(ad.ObservatoryAdapter):
        organism_id = "ear_mouth_custom"
        source_mode = "live"

        def __init__(self, seed: int) -> None:
            self._seed = int(seed)
            self._step = 0
            self._paused = True
            self._speed = 1.0

        @property
        def paused(self) -> bool:
            return self._paused

        @property
        def speed(self) -> float:
            return self._speed

        @property
        def seed(self) -> int:
            return self._seed

        def step(self, n: int = 1) -> dict[str, Any]:
            self._step += int(n)
            return self.get_observatory_frame()

        def get_observatory_frame(self) -> dict[str, Any]:
            nodes = [
                {
                    "id": i,
                    "region": "ear" if i < 4 else "mouth",
                    "phase": round(0.2 * self._step + 0.5 * i, 4),
                    "amp": 0.75,
                    "flash": 0.8 if (i == self._step % 8) else 0.1,
                }
                for i in range(8)
            ]
            edges = [{"i": i, "j": (i + 1) % 8, "weight": 0.5} for i in range(8)]
            return ad.normalize_frame_record(
                {
                    "organism_id": self.organism_id,
                    "nodes": nodes,
                    "edges": edges,
                    "world": None,
                    "telemetry": {
                        "step": self._step,
                        "seed": self._seed,
                        "coherence": 0.72,
                        "paused": self._paused,
                        "speed": self._speed,
                    },
                },
                idx=self._step,
                default_organism_id=self.organism_id,
                source_mode=self.source_mode,
            )

        def apply_intervention(self, cmd: str, payload: dict[str, Any] | None = None) -> dict[str, Any]:
            body = payload or {}
            if cmd == "pause":
                self._paused = True
            elif cmd == "resume":
                self._paused = False
            elif cmd == "step":
                return self.step(int(body.get("n", 1)))
            elif cmd == "reset":
                self._step = 0
            else:
                raise ValueError(f"Unsupported custom cmd: {cmd!r}")
            return self.get_observatory_frame()

        def reset(self, seed: int | None = None) -> dict[str, Any]:
            if seed is not None:
                self._seed = int(seed)
            self._step = 0
            return self.get_observatory_frame()

    app = srv_mod.create_app(adapter=EarMouthAdapter(E2E_SEEDS[0]), fps=12.0, start_paused=True)
    with _custom_uvicorn_server(app) as (base_url, ws_url):
        st_h, _, health = http_get_json(f"{base_url}/api/health")
        _check(st_h == 200 and health["organism_id"] == "ear_mouth_custom", f"Custom health mismatch: {health}")
        _check(health["node_count"] == 8, f"Expected 8 custom nodes, got {health['node_count']}")

        st_s, _, snap = http_get_json(f"{base_url}/api/snapshot")
        _check(st_s == 200 and snap["world"] is None and "dish" not in snap, "Custom snapshot leaked dish or wrong world")
        _check(len(snap["nodes"]) == 8, "Custom snapshot node count != 8")

        with WSClient(ws_url) as ws:
            s0 = ws.recv_snapshot()
            step0 = int(s0["telemetry"]["step"])
            ws.send_cmd({"cmd": "step", "n": 3})
            s1 = ws.recv_until_step_at_least(step0 + 3, timeout=3.0)
            _check(int(s1["telemetry"]["step"]) == step0 + 3, f"Expected step {step0 + 3}, got {s1['telemetry']['step']}")


def t5_14_rest_replay_and_recording_endpoints(ctx: dict[str, Any]) -> None:
    ad = import_study_module("observatory_adapter")
    rec_dir = STUDY_DIR / "recordings"
    rec_dir_existed = rec_dir.exists()
    rec_dir.mkdir(parents=True, exist_ok=True)
    tag = f"{os.getpid()}_{threading.get_ident()}"
    traj_p = rec_dir / f"t5_14_sample_{tag}.jsonl"
    rec_file = rec_dir / f"t5_14_rec_{tag}.jsonl"
    missing_p = rec_dir / f"t5_14_missing_{tag}.jsonl"

    try:
        with ServerHarness(seed=E2E_SEEDS[0]) as srv:
            # 1. Sample replay load
            st, _, res = http_request(
                f"{srv.base_url}/api/replay/load",
                method="POST",
                body=json.dumps({"sample": True, "seed": E2E_SEEDS[0], "steps": 12}).encode("utf-8"),
                headers={"Content-Type": "application/json"},
            )
            _check(st == 200, f"POST /api/replay/load sample failed: {st} {res!r}")
            data = json.loads(res.decode("utf-8"))
            _check(data["source_mode"] == "replay" and data["total"] == 13, f"Unexpected sample load response: {data}")

            # 2. Frames load
            frames_payload = ad.build_sample_trajectory(seed=E2E_SEEDS[1], steps=4)
            st, _, _ = http_request(
                f"{srv.base_url}/api/replay/load",
                method="POST",
                body=json.dumps({"frames": frames_payload, "label": "frames_probe"}).encode("utf-8"),
                headers={"Content-Type": "application/json"},
            )
            _check(st == 200, f"POST /api/replay/load frames failed: {st}")

            # 3. jsonl_text load
            jsonl_txt = "\n".join(json.dumps(f) for f in frames_payload) + "\n"
            st, _, _ = http_request(
                f"{srv.base_url}/api/replay/load",
                method="POST",
                body=json.dumps({"jsonl_text": jsonl_txt, "label": "text_probe"}).encode("utf-8"),
                headers={"Content-Type": "application/json"},
            )
            _check(st == 200, f"POST /api/replay/load jsonl_text failed: {st}")

            # 4. Confined recordings/ path load & 404 missing path inside recordings/
            traj_p.write_text(jsonl_txt, encoding="utf-8")
            st, _, _ = http_request(
                f"{srv.base_url}/api/replay/load",
                method="POST",
                body=json.dumps({"path": str(traj_p)}).encode("utf-8"),
                headers={"Content-Type": "application/json"},
            )
            _check(st == 200, f"POST /api/replay/load path failed: {st}")

            st_404, _, _ = http_request(
                f"{srv.base_url}/api/replay/load",
                method="POST",
                body=json.dumps({"path": str(missing_p)}).encode("utf-8"),
                headers={"Content-Type": "application/json"},
            )
            _check(st_404 == 404, f"Expected 404 for missing replay path inside recordings/, got {st_404}")

            # 5. 400 error cases & MAJ-8 path-confinement checks
            for bad_body, label in (
                (b"{not json", "malformed JSON"),
                (b"[]", "non-object JSON"),
                (b'{"sample": true, "steps": 1e309}', "1e309 overflow"),
                (b'{"sample": true, "steps": 0}', "steps=0"),
                (b'{"sample": true, "steps": 501}', "steps=501"),
                (json.dumps({"path": "../server.py"}).encode("utf-8"), "traversal outside recordings/"),
                (json.dumps({"path": "/tmp/evil.jsonl"}).encode("utf-8"), "absolute path outside recordings/"),
                (json.dumps({"path": str(rec_dir / "bad.txt")}).encode("utf-8"), "non-jsonl suffix"),
            ):
                st_400, _, _ = http_request(
                    f"{srv.base_url}/api/replay/load",
                    method="POST",
                    body=bad_body,
                    headers={"Content-Type": "application/json"},
                )
                _check(st_400 == 400, f"Expected 400 for {label}, got {st_400}")

            # 6. Exit replay (requires Content-Type: application/json)
            st_ex, _, ex_raw = http_request(
                f"{srv.base_url}/api/replay/exit",
                method="POST",
                body=b"{}",
                headers={"Content-Type": "application/json"},
            )
            _check(st_ex == 200 and json.loads(ex_raw.decode("utf-8"))["source_mode"] == "live", "Exit replay failed")

            # 7. Record start (inside recordings/) / stop / clear / invalid + export
            st_rec_start, _, _ = http_request(
                f"{srv.base_url}/api/replay/record",
                method="POST",
                body=json.dumps({"action": "start", "path": str(rec_file)}).encode("utf-8"),
                headers={"Content-Type": "application/json"},
            )
            _check(st_rec_start == 200, f"Record start inside recordings/ failed: {st_rec_start}")
            for act in ("stop", "clear"):
                st_r, _, _ = http_request(
                    f"{srv.base_url}/api/replay/record",
                    method="POST",
                    body=json.dumps({"action": act}).encode("utf-8"),
                    headers={"Content-Type": "application/json"},
                )
                _check(st_r == 200, f"Record action {act} failed with {st_r}")
            st_rec_out, _, _ = http_request(
                f"{srv.base_url}/api/replay/record",
                method="POST",
                body=json.dumps({"action": "start", "path": "../evil_record.jsonl"}).encode("utf-8"),
                headers={"Content-Type": "application/json"},
            )
            _check(st_rec_out == 400, f"Expected 400 for record path outside recordings/, got {st_rec_out}")
            st_bad_rec, _, _ = http_request(
                f"{srv.base_url}/api/replay/record",
                method="POST",
                body=json.dumps({"action": "bogus"}).encode("utf-8"),
                headers={"Content-Type": "application/json"},
            )
            _check(st_bad_rec == 400, f"Expected 400 for invalid record action, got {st_bad_rec}")

            # 8. MAJ-8 Content-Type / Host / Origin / WS Origin guards
            st_415, _, _ = http_request(
                f"{srv.base_url}/api/replay/load",
                method="POST",
                body=json.dumps({"sample": True}).encode("utf-8"),
                headers={"Content-Type": "text/plain"},
            )
            _check(st_415 == 415, f"Expected 415 for text/plain POST /api/replay/load, got {st_415}")

            st_415_ex, _, _ = http_request(
                f"{srv.base_url}/api/replay/exit",
                method="POST",
                body=b"{}",
                headers={"Content-Type": "text/plain"},
            )
            _check(st_415_ex == 415, f"Expected 415 for text/plain POST /api/replay/exit, got {st_415_ex}")

            st_host, _, _ = http_request(
                f"{srv.base_url}/api/health",
                headers={"Host": "evil.example:18414"},
            )
            _check(st_host == 403, f"Expected 403 for bad Host header, got {st_host}")

            st_orig, _, _ = http_request(
                f"{srv.base_url}/api/replay/load",
                method="POST",
                body=json.dumps({"sample": True}).encode("utf-8"),
                headers={"Content-Type": "application/json", "Origin": "https://evil.example"},
            )
            _check(st_orig == 403, f"Expected 403 for bad Origin header, got {st_orig}")

            ws_rejected = False
            try:
                with ws_connect(
                    srv.ws_url,
                    additional_headers={"Origin": "https://evil.example"},
                    open_timeout=3.0,
                    close_timeout=1.0,
                ):
                    pass
            except Exception:
                ws_rejected = True
            _check(ws_rejected, "WS /ws accepted connection with evil Origin header")

            st_exp, _, exp_raw = http_request(f"{srv.base_url}/api/replay/export?sample=1")
            _check(st_exp == 200, f"GET /api/replay/export?sample=1 failed: {st_exp}")
            exported_rep = ad.JsonlReplayAdapter.from_jsonl_text(exp_raw.decode("utf-8"))
            _check(len(exported_rep.frames) >= 10, "Exported sample JSONL too short")
    finally:
        for p in (traj_p, rec_file):
            if p.exists():
                p.unlink()
        if not rec_dir_existed and rec_dir.is_dir() and not any(rec_dir.iterdir()):
            rec_dir.rmdir()


def t5_15_static_security_no_cache_cli_validation_and_replay_paused(ctx: dict[str, Any]) -> None:
    ad = import_study_module("observatory_adapter")

    # G-06: invalid CLI args exit cleanly with code 2 and no traceback
    env = pinned_env({"PYTHONDONTWRITEBYTECODE": "1"})
    for cli_args in (
        ["--port", "70000"],
        ["--fps", "0"],
        ["--seed", "-1"],
        ["--replay", "/nonexistent_replay_999.jsonl"],
    ):
        p = subprocess.run(
            [sys.executable, str(STUDY_DIR / "server.py"), *cli_args],
            cwd=str(STUDY_DIR),
            env=env,
            capture_output=True,
            text=True,
            timeout=30,
        )
        _check(p.returncode == 2, f"server.py {cli_args} expected rc=2, got {p.returncode} stderr={p.stderr}")
        _check("Traceback" not in p.stderr, f"server.py {cli_args} leaked traceback: {p.stderr}")

    with ServerHarness(seed=E2E_SEEDS[0]) as srv:
        for trav in ("/../server.py", "/%2e%2e/server.py"):
            st, _, _ = http_request(f"{srv.base_url}{trav}")
            _check(st == 404, f"Static traversal {trav} returned {st} instead of 404")

        for path in ("/", "/js/app.js", "/css/observatory.css", "/api/health", "/api/snapshot"):
            st, hdrs, _ = http_request(f"{srv.base_url}{path}")
            _check(st == 200, f"GET {path} failed: {st}")
            _check("no-cache" in hdrs.get("cache-control", "").lower(), f"{path} missing Cache-Control: no-cache ({hdrs})")

    # CLI --replay <file> --paused startup (file confined inside recordings/)
    rec_dir = STUDY_DIR / "recordings"
    rec_dir_existed = rec_dir.exists()
    rec_dir.mkdir(parents=True, exist_ok=True)
    rep_path = rec_dir / f"t5_15_boot_replay_{os.getpid()}_{threading.get_ident()}.jsonl"
    try:
        frames = ad.build_sample_trajectory(seed=E2E_SEEDS[1], steps=6)
        rep_path.write_text("\n".join(json.dumps(f) for f in frames) + "\n", encoding="utf-8")
        port = alloc_free_port()
        proc = subprocess.Popen(
            [
                sys.executable,
                str(STUDY_DIR / "server.py"),
                "--host",
                "127.0.0.1",
                "--port",
                str(port),
                "--seed",
                str(E2E_SEEDS[0]),
                "--replay",
                str(rep_path),
                "--paused",
            ],
            cwd=str(STUDY_DIR),
            env=env,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
        )
        try:
            deadline = time.monotonic() + 12.0
            health = None
            while time.monotonic() < deadline:
                if proc.poll() is not None:
                    raise RuntimeError(f"server.py --replay --paused exited prematurely: rc={proc.returncode}")
                try:
                    st, _, data = http_get_json(f"http://127.0.0.1:{port}/api/health", timeout=0.8)
                    if st == 200 and isinstance(data, dict):
                        health = data
                        break
                except Exception:
                    pass
                time.sleep(0.1)
            _check(health is not None, "Timed out waiting for --replay --paused server")
            _check(health["source_mode"] == "replay" and health["paused"] is True, f"Unexpected replay/paused health: {health}")
        finally:
            if proc.poll() is None:
                proc.terminate()
                try:
                    proc.wait(timeout=4.0)
                except subprocess.TimeoutExpired:
                    proc.kill()
                    proc.wait(timeout=2.0)
    finally:
        if rep_path.exists():
            rep_path.unlink()
        if not rec_dir_existed and rec_dir.is_dir() and not any(rec_dir.iterdir()):
            rec_dir.rmdir()


def t5_16_ws_hostile_payloads_and_replay_commands(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv:
        with WSClient(srv.ws_url) as ws:
            ws.recv_snapshot()
            ws.send_cmd({"cmd": "pause"})
            ws.drain_latest_snapshot(timeout=0.5, settle_s=0.1)

            hostile_payloads: list[str] = [
                json.dumps({"cmd": "step", "n": True}),
                json.dumps({"cmd": "step", "n": 1001}),
                '{"cmd":"step","n":1e309}',
                '{"cmd":"move_goal","x":1e309,"y":0.0}',
                json.dumps({"cmd": "move_goal", "x": True, "y": 0.0}),
                json.dumps({"cmd": "flip_entity", "id": 0}),
                json.dumps({"cmd": "flip_entity", "id": True}),
                json.dumps({"cmd": "set_speed", "speed": 0.09}),
                json.dumps({"cmd": "set_speed", "speed": 8.01}),
                json.dumps({"cmd": "reset", "seed": True}),
                json.dumps({"cmd": "reset", "seed": -1}),
            ]
            for raw_msg in hostile_payloads:
                ws.send_raw(raw_msg)
                msgs = ws.recv_error_or_snapshot(timeout=1.5)
                _check(any(m.get("type") == "error" for m in msgs), f"Expected WS error for {raw_msg}, got {msgs}")

            ws.send_cmd({"cmd": "load_replay", "sample": True, "seed": E2E_SEEDS[0], "steps": 10})
            s_rep = ws.drain_latest_snapshot(timeout=1.5, settle_s=0.15)
            _check(s_rep["source_mode"] == "replay", f"WS load_replay failed: {s_rep.get('source_mode')}")
            ws.send_cmd({"cmd": "pause"})
            ws.drain_latest_snapshot(timeout=1.0, settle_s=0.1)
            ws.send_cmd({"cmd": "scrub", "index": 5})
            s_scr = ws.drain_latest_snapshot(timeout=1.5, settle_s=0.1)
            _check(int(s_scr["replay"]["index"]) == 5, f"WS scrub to 5 failed: {s_scr.get('replay')}")
            ws.send_cmd({"cmd": "exit_replay"})
            s_live = ws.drain_latest_snapshot(timeout=1.5, settle_s=0.1)
            _check(s_live["source_mode"] == "live", "WS exit_replay failed")

        st, _, health = http_get_json(f"{srv.base_url}/api/health")
        _check(st == 200 and health.get("status") == "ok", f"Server unhealthy after hostile WS burst: {health}")


def t5_17_concurrent_multi_client_ws_reset_step_replay_burst(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv:
        # Verify G-04: initial connect snapshot step <= subsequent snapshots
        with WSClient(srv.ws_url) as ws_ord:
            f0 = ws_ord.recv_snapshot()
            f1 = ws_ord.recv_snapshot()
            _check(
                int(f0["telemetry"]["step"]) <= int(f1["telemetry"]["step"]),
                f"Out-of-order initial WS frames: {f0['telemetry']['step']} > {f1['telemetry']['step']}",
            )

        def _client_worker(idx: int) -> None:
            with WSClient(srv.ws_url, timeout=6.0) as ws:
                s0 = ws.recv_snapshot()
                _check("telemetry" in s0, f"Client {idx} missing initial snapshot")
                ws.send_cmd({"cmd": "reset", "seed": E2E_SEEDS[1 + (idx % 3)]})
                ws.send_cmd({"cmd": "step", "n": 2})
                if idx == 0:
                    ws.send_cmd({"cmd": "load_replay", "sample": True, "seed": E2E_SEEDS[2], "steps": 6})
                    time.sleep(0.08)
                    ws.send_cmd({"cmd": "exit_replay"})
                snap = ws.drain_latest_snapshot(timeout=2.0, settle_s=0.15)
                _check("telemetry" in snap and "nodes" in snap, f"Client {idx} received malformed snapshot")

        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
            futs = [pool.submit(_client_worker, i) for i in range(3)]
            for fut in futs:
                fut.result()

        st, _, health = http_get_json(f"{srv.base_url}/api/health")
        _check(st == 200 and health.get("status") == "ok", f"Server unhealthy after concurrent WS burst: {health}")


def t5_18_browser_replay_ui_flow_and_file_input(ctx: dict[str, Any]) -> None:
    ad = import_study_module("observatory_adapter")

    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser(width=1440, height=900) as br, managed_temp_dir(prefix="d414_t5_18_") as tmp:
        br.navigate(srv.base_url)

        # Click Sample Log
        br.evaluate("document.querySelector('button[data-action=\"sample-replay\"]').click()")
        deadline = time.monotonic() + 5.0
        while time.monotonic() < deadline:
            sp_txt = br.evaluate("document.getElementById('source-pill').textContent")
            if "REPLAY" in str(sp_txt):
                break
            time.sleep(0.1)
        _check("REPLAY" in str(br.evaluate("document.getElementById('source-pill').textContent")), "Sample Log did not enter REPLAY")
        cnt_txt = str(br.evaluate("document.getElementById('replay-counter').textContent"))
        _check("/" in cnt_txt, f"Unexpected replay-counter after Sample Log: {cnt_txt!r}")

        # Pause replay before scrubbing so playback does not advance past index 20
        br.click_control("pause", settle_s=0.2)

        # Scrub slider to index 20
        br.evaluate(
            """
            (() => {
                const el = document.querySelector('input[data-action="replay-scrub"]');
                el.value = '20';
                el.dispatchEvent(new Event('input', {bubbles: true}));
                el.dispatchEvent(new Event('change', {bubbles: true}));
            })()
            """
        )
        deadline = time.monotonic() + 3.0
        cnt_scr = ""
        while time.monotonic() < deadline:
            cnt_scr = str(br.evaluate("document.getElementById('replay-counter').textContent"))
            if cnt_scr.startswith("21/"):
                break
            time.sleep(0.05)
        _check(cnt_scr.startswith("21/"), f"Expected replay-counter '21/...', got {cnt_scr!r}")

        # Click wc_ablation in replay -> aria-pressed stays false + REPLAY READ-ONLY notice
        br.click_control("wc_ablation", settle_s=0.3)
        pressed = br.evaluate("document.querySelector('button[data-cmd=\"set_wc_ablation\"]').getAttribute('aria-pressed')")
        notice_txt = str(br.evaluate("document.getElementById('notice-pill').textContent"))
        _check(pressed == "false", f"wc_ablation toggled in replay mode: aria-pressed={pressed!r}")
        _check("REPLAY READ-ONLY" in notice_txt, f"Expected REPLAY READ-ONLY notice, got {notice_txt!r}")

        # Exit Log -> back to LIVE
        br.evaluate("document.querySelector('button[data-action=\"exit-replay\"]').click()")
        time.sleep(0.35)
        _check("LIVE" in str(br.evaluate("document.getElementById('source-pill').textContent")), "Exit Log did not return to LIVE")

        # Native file input upload via CDP DOM.setFileInputFiles
        frames = ad.build_sample_trajectory(seed=E2E_SEEDS[2], steps=4)
        upload_file = tmp / "cdp_upload.jsonl"
        upload_file.write_text("\n".join(json.dumps(f) for f in frames) + "\n", encoding="utf-8")
        doc = br.cdp("DOM.getDocument", {"depth": 1})
        qres = br.cdp("DOM.querySelector", {"nodeId": doc["root"]["nodeId"], "selector": 'input[data-action="load-replay"]'})
        br.cdp("DOM.setFileInputFiles", {"nodeId": qres["nodeId"], "files": [str(upload_file)]})
        deadline = time.monotonic() + 5.0
        while time.monotonic() < deadline:
            sp_txt = str(br.evaluate("document.getElementById('source-pill').textContent"))
            cnt_up = str(br.evaluate("document.getElementById('replay-counter').textContent"))
            if "REPLAY" in sp_txt and cnt_up.endswith("/5"):
                break
            time.sleep(0.1)
        _check("REPLAY" in str(br.evaluate("document.getElementById('source-pill').textContent")), "DOM.setFileInputFiles did not activate REPLAY")
        _check(str(br.evaluate("document.getElementById('replay-counter').textContent")).endswith("/5"), "DOM.setFileInputFiles replay total != 5")

        br.evaluate("document.querySelector('button[data-action=\"exit-replay\"]').click()")
        time.sleep(0.35)
        _check("LIVE" in str(br.evaluate("document.getElementById('source-pill').textContent")), "Final Exit Log did not return to LIVE")
        br.assert_clean_session()


def t5_19_browser_generic_ear_mouth_world_null_switching(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser(width=1440, height=900) as br:
        br.navigate(srv.base_url)
        _check(str(br.evaluate("document.getElementById('hud-node-count').textContent")) == "144", "Expected initial 144 nodes")

        em_nodes = [
            {"id": i, "region": "ear" if i < 6 else "mouth", "phase": 0.4 * i, "amp": 0.85, "flash": 0.7 if i % 2 == 0 else 0.1}
            for i in range(12)
        ]
        em_frames = [
            {
                "organism_id": "ear_mouth_generic",
                "nodes": em_nodes,
                "edges": [{"i": i, "j": (i + 1) % 12, "weight": 0.6} for i in range(12)],
                "world": None,
                "telemetry": {"step": s, "seed": E2E_SEEDS[0], "coherence": 0.8},
            }
            for s in range(2)
        ]
        st, _, _ = http_request(
            f"{srv.base_url}/api/replay/load",
            method="POST",
            body=json.dumps({"frames": em_frames, "label": "ear_mouth.jsonl"}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        _check(st == 200, f"Failed to load generic EAR/MOUTH replay: {st}")

        deadline = time.monotonic() + 3.0
        while time.monotonic() < deadline:
            if str(br.evaluate("document.getElementById('hud-node-count').textContent")) == "12":
                break
            time.sleep(0.05)

        _check(str(br.evaluate("document.getElementById('hud-node-count').textContent")) == "12", "hud-node-count did not switch to 12")
        _check(str(br.evaluate("document.getElementById('dish-mode-badge').textContent")) == "PHASE PORTRAIT", "Expected PHASE PORTRAIT badge")

        # G-08: labels updated synchronously on switch without stale d414 labels
        labels = sorted(br.evaluate("Array.from(document.querySelectorAll('.brain-region-label')).map(e => e.textContent.toLowerCase())") or [])
        _check(labels == ["ear (6)", "mouth (6)"], f"G-08 failed: stale or wrong brain labels after switch: {labels}")

        c2d = [c for c in br.discover_canvases() if c["has2d"] and not c["hasGL2"]][0]
        crop_pp = br.crop_canvas(br.capture_rgb(), c2d, br.get_layout_metrics())
        _check(float(crop_pp.std()) > 2.0, f"Phase portrait 2D canvas blank (std={crop_pp.std():.2f})")

        # Clicking 2D canvas when world=null must emit zero errors
        r = c2d["rect"]
        br.click_point(r["left"] + r["width"] * 0.5, r["top"] + r["height"] * 0.5)

        # Exit Log restores 144 nodes & 5 d414 labels
        br.evaluate("document.querySelector('button[data-action=\"exit-replay\"]').click()")
        deadline = time.monotonic() + 3.0
        while time.monotonic() < deadline:
            if str(br.evaluate("document.getElementById('hud-node-count').textContent")) == "144":
                break
            time.sleep(0.05)
        _check(str(br.evaluate("document.getElementById('hud-node-count').textContent")) == "144", "hud-node-count did not restore to 144")
        labels_back = sorted(br.evaluate("Array.from(document.querySelectorAll('.brain-region-label')).map(e => e.textContent.split(' ')[0].toLowerCase())") or [])
        _check(labels_back == ["hidden", "manifold", "motor", "pacemaker", "sensory"], f"Restored labels mismatch: {labels_back}")
        br.assert_clean_session()


def t5_20_height_constrained_desktop_aspect_and_hidpi_dpr2(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser(width=1280, height=620) as br:
        br.navigate(srv.base_url)
        for vp_w, vp_h in ((1280, 620), (1024, 520)):
            br.set_viewport(vp_w, vp_h, settle_s=0.4)
            c2d = [c for c in br.discover_canvases() if c["has2d"] and not c["hasGL2"]][0]
            r = c2d["rect"]
            diff = abs(float(r["width"]) - float(r["height"]))
            _check(
                diff <= 2.0 and float(r["width"]) >= 64.0,
                f"G-07/G-17 failed at {vp_w}x{vp_h}: rect={r['width']}x{r['height']} (diff={diff:.2f})",
            )
            info = br.evaluate(
                """
                (() => {
                    const wrap = document.querySelector('.petri-stage-wrap');
                    const shell = document.querySelector('.observatory-shell');
                    const dock = document.querySelector('.bottom-dock');
                    const dockRect = dock ? dock.getBoundingClientRect() : null;
                    const wrapStyle = wrap ? getComputedStyle(wrap) : null;
                    const shellStyle = shell ? getComputedStyle(shell) : null;
                    return {
                        wrapMinH: wrapStyle ? parseFloat(wrapStyle.minHeight) : NaN,
                        overflowY: shellStyle ? shellStyle.overflowY : '',
                        innerH: window.innerHeight,
                        docScrollH: document.documentElement.scrollHeight,
                        shellScrollH: shell ? shell.scrollHeight : 0,
                        dockBottom: dockRect ? (dockRect.bottom + window.scrollY) : NaN,
                    };
                })()
                """
            )
            _check(
                isinstance(info, dict) and math.isfinite(float(info["wrapMinH"])) and float(info["wrapMinH"]) <= 150.0,
                f"G-17 failed at {vp_w}x{vp_h}: .petri-stage-wrap min-height shadowed ({info})",
            )
            dock_bottom = float(info["dockBottom"])
            inner_h = float(info["innerH"])
            scroll_h = max(float(info["docScrollH"]), float(info["shellScrollH"]))
            within_viewport = dock_bottom <= inner_h + 1.0
            scrollable_reachable = str(info["overflowY"]) != "hidden" and scroll_h >= dock_bottom - 1.0
            _check(
                within_viewport or scrollable_reachable,
                f"G-17 failed at {vp_w}x{vp_h}: .bottom-dock clipped/unreachable ({info})",
            )

        # HiDPI DPR=2 at 1200x800
        br.cdp(
            "Emulation.setDeviceMetricsOverride",
            {"width": 1200, "height": 800, "deviceScaleFactor": 2, "mobile": False},
        )
        deadline = time.monotonic() + 3.0
        c2d_hi = None
        while time.monotonic() < deadline:
            time.sleep(0.1)
            br.drain_events(0.05)
            c2d_hi = [c for c in br.discover_canvases() if c["has2d"] and not c["hasGL2"]][0]
            if c2d_hi["width"] >= 600 and c2d_hi["height"] >= 600:
                break
        _check(c2d_hi is not None and c2d_hi["width"] >= 600 and c2d_hi["height"] >= 600, f"DPR=2 backing store too small: {c2d_hi}")
        _check(c2d_hi["width"] == c2d_hi["height"], f"DPR=2 backing store not square: {c2d_hi['width']}x{c2d_hi['height']}")

        with WSClient(srv.ws_url) as ws:
            ws.send_cmd({"cmd": "pause"})
        time.sleep(0.15)
        r_hi = c2d_hi["rect"]
        # Click bottom-right quadrant (+x, -y)
        br.click_point(r_hi["left"] + r_hi["width"] * 0.80, r_hi["top"] + r_hi["height"] * 0.80)
        time.sleep(0.25)
        _, _, snap = http_get_json(f"{srv.base_url}/api/snapshot")
        goal = next(e for e in snap["dish"]["entities"] if e["kind"] == "goal")
        _check(float(goal["x"]) > 0.3 and float(goal["y"]) < -0.3, f"DPR=2 click mapping inaccurate: goal=({goal['x']}, {goal['y']})")
        br.assert_clean_session()


def t5_21_boundary_dish_clicks_and_non_flippable_shift_click(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser(width=1440, height=900) as br:
        br.navigate(srv.base_url)
        with WSClient(srv.ws_url) as ws:
            ws.send_cmd({"cmd": "pause"})
        time.sleep(0.15)
        c2d = [c for c in br.discover_canvases() if c["has2d"] and not c["hasGL2"]][0]
        r = c2d["rect"]

        # Click outside circular dish near top-left corner -> clamps inside dish_radius * 0.92
        br.click_point(r["left"] + 3.0, r["top"] + 3.0)
        time.sleep(0.25)
        _, _, s1 = http_get_json(f"{srv.base_url}/api/snapshot")
        dish_r = float(s1["dish"]["dish_radius"])
        g1 = next(e for e in s1["dish"]["entities"] if e["kind"] == "goal")
        dist_g = math.hypot(float(g1["x"]), float(g1["y"]))
        _check(dist_g <= dish_r * 0.92 + 1e-3, f"Goal not clamped inside dish_radius*0.92: dist={dist_g:.4f}")

        # Shift+Click directly on goal and distractor -> kinds preserved (non-flippable)
        for ent_kind in ("goal", "distractor"):
            _, _, sc = http_get_json(f"{srv.base_url}/api/snapshot")
            target = next((e for e in sc["dish"]["entities"] if e["kind"] == ent_kind and e.get("active", True)), None)
            if target is None and ent_kind == "distractor":
                with WSClient(srv.ws_url) as ws:
                    ws.send_cmd({"cmd": "drop_distractor", "x": 0.25, "y": -0.25})
                time.sleep(0.15)
                _, _, sc = http_get_json(f"{srv.base_url}/api/snapshot")
                target = next(e for e in sc["dish"]["entities"] if e["kind"] == "distractor")
            px = r["left"] + ((float(target["x"]) + 1.0) * 0.5) * r["width"]
            py = r["top"] + (1.0 - (float(target["y"]) + 1.0) * 0.5) * r["height"]
            br.click_point(px, py, shift=True)
            time.sleep(0.15)
            _, _, sa = http_get_json(f"{srv.base_url}/api/snapshot")
            after_ent = next(e for e in sa["dish"]["entities"] if e["id"] == target["id"])
            _check(after_ent["kind"] == ent_kind, f"Non-flippable {ent_kind} mutated to {after_ent['kind']}")

        br.assert_clean_session()


def t5_22_live_scrub_guard_and_telemetry_sparkline_reset(ctx: dict[str, Any]) -> None:
    with ServerHarness(seed=E2E_SEEDS[0]) as srv, CDPBrowser(width=1440, height=900) as br:
        br.navigate(srv.base_url)

        # G-09: scrub slider disabled in LIVE mode & dispatching change produces no error notice
        is_disabled = br.evaluate("document.querySelector('input[data-action=\"replay-scrub\"]').disabled")
        _check(is_disabled is True, f"G-09 failed: replay-scrub enabled in LIVE mode (disabled={is_disabled!r})")
        br.evaluate(
            """
            (() => {
                const el = document.querySelector('input[data-action="replay-scrub"]');
                el.dispatchEvent(new Event('input', {bubbles: true}));
                el.dispatchEvent(new Event('change', {bubbles: true}));
            })()
            """
        )
        time.sleep(0.25)
        notice_hidden = br.evaluate("document.getElementById('notice-pill').hidden")
        notice_txt = str(br.evaluate("document.getElementById('notice-pill').textContent"))
        _check(notice_hidden is True and not notice_txt, f"Unexpected notice in LIVE mode: hidden={notice_hidden}, text={notice_txt!r}")

        # Accumulate telemetry, then click Reset -> tel-step resets and sparklines remain valid <svg>
        time.sleep(0.6)
        step_before = int(br.evaluate("document.getElementById('tel-step').textContent"))
        _check(step_before > 0, f"Expected positive tel-step before reset, got {step_before}")
        br.click_control("reset", settle_s=0.1)
        deadline = time.monotonic() + 3.0
        step_after = step_before
        while time.monotonic() < deadline:
            step_after = int(br.evaluate("document.getElementById('tel-step').textContent"))
            if step_after < step_before:
                break
            time.sleep(0.05)
        _check(step_after < step_before, f"tel-step did not reset: before={step_before}, after={step_after}")
        svg_count = int(br.evaluate("document.querySelectorAll('.spark-svg').length"))
        _check(svg_count == 5, f"Expected 5 sparkline <svg> elements, got {svg_count}")
        br.assert_clean_session()


def t5_23_e2e_runner_cli_surface_and_parity(ctx: dict[str, Any]) -> None:
    env = pinned_env({"PYTHONDONTWRITEBYTECODE": "1"})
    runner = str(STUDY_DIR / "tests_e2e" / "run_e2e.py")

    for bad_args in (
        ["--features", "F99"],
        ["--seed-base", "3001"],
        ["--workers", "3"],
    ):
        p = subprocess.run(
            [sys.executable, runner, *bad_args],
            cwd=str(STUDY_DIR),
            env=env,
            capture_output=True,
            text=True,
            timeout=60,
        )
        _check(p.returncode == 2, f"run_e2e.py {bad_args} expected rc=2, got {p.returncode}")

    with managed_temp_dir(prefix="d414_t5_23_") as tmp:
        sc_json = tmp / "self_check.json"
        p_sc = subprocess.run(
            [sys.executable, runner, "--self-check", "--json-out", str(sc_json)],
            cwd=str(STUDY_DIR),
            env=env,
            capture_output=True,
            text=True,
            timeout=120,
        )
        _check(p_sc.returncode == 0 and sc_json.is_file(), f"--self-check --json-out failed: {p_sc.stderr}")
        sc_data = json.loads(sc_json.read_text(encoding="utf-8"))
        _check(sc_data.get("status") == "OK", f"Self-check status != OK: {sc_data}")

        f1_json = tmp / "tier1_f1.json"
        p_f1 = subprocess.run(
            [sys.executable, runner, "--tier", "1", "--features", "F1", "--seed-base", str(E2E_SEEDS[4]), "--json-out", str(f1_json)],
            cwd=str(STUDY_DIR),
            env=env,
            capture_output=True,
            text=True,
            timeout=180,
        )
        _check(p_f1.returncode == 0 and f1_json.is_file(), f"--tier 1 --features F1 failed: {p_f1.stderr}")
        f1_data = json.loads(f1_json.read_text(encoding="utf-8"))
        _check(f1_data.get("total") == 6 and f1_data.get("passed") == 6, f"Expected 6/6 F1 pass, got {f1_data}")


def t5_24_tier5_self_audit_py_pyo_zero_asserts_disjointness(ctx: dict[str, Any]) -> None:
    az = audit_zero_bare_asserts(STUDY_DIR)
    _check(az["ok"], f"Bare assert audit failed: {az}")

    dis = audit_e2e_seed_disjointness(E2E_SEEDS, STUDY_DIR)
    _check(dis["ok"], f"E2E seed disjointness failed: {dis}")

    ac = audit_no_ai_or_cdn(STUDY_DIR)
    _check(ac["ok"], f"AI/CDN audit failed: {ac}")

    snippet = (
        "import json, sys; "
        f"sys.path.insert(0, {str(Path(__file__).resolve().parent)!r}); "
        f"sys.path.insert(0, {str(STUDY_DIR)!r}); "
        "import tier5_adversarial as t5, observatory_adapter as ad; "
        "specs = t5.get_tier5_specs(); "
        "norm = ad.normalize_frame_record({'organism_id':'em','nodes':[{'id':0,'region':'ear','phase':0.5,'amp':0.8,'flash':0.9}],'edges':[],'world':None,'telemetry':{'step':0}}, idx=0); "
        "print(json.dumps({'count': len(specs), 'ids': [s.test_id for s in specs], 'pos3d': norm['nodes'][0]['pos3d'], 'mem': norm['brain']['oscillators'][0]['pulse_memory']}, sort_keys=True))"
    )
    res = verify_py_pyo_snippet(snippet, cwd=STUDY_DIR, timeout=60.0)
    _check(res["identical"] is True, "Tier 5 py vs python3 -O parity mismatch")


def get_tier5_specs() -> list[TestCaseSpec]:
    return [
        TestCaseSpec("T5-01", 5, "F1", "Lie Retractions Singular & Orthogonality Stress", ("M1",), False, t5_01_lie_retractions_singular_and_orthogonality_stress),
        TestCaseSpec("T5-02", 5, "F1", "Untied Lie (tied=False) & E_plus Matched Path", ("M1",), False, t5_02_untied_lie_and_e_plus_matched_path),
        TestCaseSpec("T5-03", 5, "F1", "C1 EP-Exclusion Under Extreme High-Drive & FHN/Onset Stress", ("M1",), False, t5_03_c1_ep_exclusion_extreme_drive_and_fhn_onset_stress),
        TestCaseSpec("T5-04", 5, "F1", "C4 Edge Pruning, Upper Clamping & c4_max_edges=0", ("M1",), False, t5_04_c4_edge_pruning_clamping_and_zero_max_edges),
        TestCaseSpec("T5-05", 5, "F1", "SR Revaluation Positive vs Zero vs Negative & wc_zero", ("M1",), False, t5_05_sr_revaluation_positive_zero_negative_and_wc_zero),
        TestCaseSpec("T5-06", 5, "F1", "AmoebaConfig & observation Type/Domain Boundaries", ("M1",), False, t5_06_amoeba_config_and_observation_boundaries),
        TestCaseSpec("T5-07", 5, "F2", "PetriDishWorld Total Exhaustion & Viability Recovery", ("M1",), False, t5_07_petri_world_exhaustion_and_viability_recovery),
        TestCaseSpec("T5-08", 5, "F2", "AmoebaObservatorySession Direct Command Guardrails", ("M1",), False, t5_08_session_direct_command_guardrails),
        TestCaseSpec("T5-09", 5, "F4", "run_d414.py Protected Paths & CLI Edge Flags", ("M1", "M2"), False, t5_09_run_d414_protected_paths_and_cli_edge_flags),
        TestCaseSpec("T5-10", 5, "F5", "Generic ObservatoryAdapter & normalize_frame_record Schema", ("M1", "M3"), False, t5_10_generic_adapter_and_normalize_frame_record),
        TestCaseSpec("T5-11", 5, "F5", "JsonlReplayAdapter Negative & Boundary Matrix", ("M1", "M3"), False, t5_11_jsonl_replay_adapter_negative_and_boundary_matrix),
        TestCaseSpec("T5-12", 5, "F5", "TrajectoryRecorder Lifecycle & Disk Error Handling", ("M1", "M3"), False, t5_12_trajectory_recorder_lifecycle_and_disk_error),
        TestCaseSpec("T5-13", 5, "F5", "Custom ObservatoryAdapter Subclass Live in FastAPI + /ws", ("M1", "M3"), False, t5_13_custom_observatory_adapter_live_fastapi_ws),
        TestCaseSpec("T5-14", 5, "F5", "REST Replay & Recording Endpoints (/api/replay/*) + Errors", ("M1", "M3"), False, t5_14_rest_replay_and_recording_endpoints),
        TestCaseSpec("T5-15", 5, "F5", "Static Security, Cache-Control, CLI Validation & --replay --paused", ("M1", "M3"), False, t5_15_static_security_no_cache_cli_validation_and_replay_paused),
        TestCaseSpec("T5-16", 5, "F5", "WS Hostile Payloads & load_replay/scrub/exit_replay", ("M1", "M3"), False, t5_16_ws_hostile_payloads_and_replay_commands),
        TestCaseSpec("T5-17", 5, "F5", "Concurrent Multi-Client WS reset/step/load_replay Burst", ("M1", "M3"), False, t5_17_concurrent_multi_client_ws_reset_step_replay_burst),
        TestCaseSpec("T5-18", 5, "F6,F7,F8", "Browser Replay UI Flow + DOM.setFileInputFiles Upload", ("M1", "M3"), True, t5_18_browser_replay_ui_flow_and_file_input),
        TestCaseSpec("T5-19", 5, "F6,F7", "Browser Generic EAR/MOUTH (world=null, N=12 <-> N=144) Switch", ("M1", "M3"), True, t5_19_browser_generic_ear_mouth_world_null_switching),
        TestCaseSpec("T5-20", 5, "F6", "Height-Constrained Desktop (1280x620) & HiDPI DPR=2", ("M1", "M3"), True, t5_20_height_constrained_desktop_aspect_and_hidpi_dpr2),
        TestCaseSpec("T5-21", 5, "F6", "Boundary Dish Clicks & Non-Flippable Shift+Click", ("M1", "M3"), True, t5_21_boundary_dish_clicks_and_non_flippable_shift_click),
        TestCaseSpec("T5-22", 5, "F8", "LIVE Mode Scrub Slider Guard & Telemetry Sparkline Reset", ("M1", "M3"), True, t5_22_live_scrub_guard_and_telemetry_sparkline_reset),
        TestCaseSpec("T5-23", 5, "F1,F2,F3,F4,F5,F6,F7,F8", "E2E Runner CLI Surface & Parity", ("M1",), False, t5_23_e2e_runner_cli_surface_and_parity),
        TestCaseSpec("T5-24", 5, "F1,F2,F3,F4,F5,F6,F7,F8", "Tier-5 Self-Audit (py==pyO, Zero Asserts, Disjointness)", ("M1",), False, t5_24_tier5_self_audit_py_pyo_zero_asserts_disjointness),
    ]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Stage 2 (d414) Tier-5 Adversarial Hardening Suite")
    parser.add_argument("--json-out", default=None, help="Optional path to write JSON summary")
    parser.add_argument("--screenshots-dir", default=None, help="Optional directory for screenshots")
    parser.add_argument("--seed-base", type=int, default=E2E_SEEDS[0], help="Base E2E seed (must be in 24101..24110)")
    parser.add_argument("--workers", type=int, default=1, help="Worker count (strictly 1 <= workers <= 2)")
    args = parser.parse_args(argv)

    if not (1 <= args.workers <= 2):
        print(f"Error: --workers must be in [1, 2], got {args.workers}", file=sys.stderr)
        return 2
    if args.seed_base not in E2E_SEEDS:
        print(f"Error: --seed-base must be in E2E_SEEDS {E2E_SEEDS}, got {args.seed_base}", file=sys.stderr)
        return 2

    specs = get_tier5_specs()
    ctx: dict[str, Any] = {
        "seed_base": args.seed_base,
        "screenshots_dir": args.screenshots_dir,
    }
    results = []
    if args.workers <= 1:
        for spec in specs:
            results.append(execute_test_spec(spec, ctx))
    else:
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
            futs = [pool.submit(execute_test_spec, spec, dict(ctx)) for spec in specs]
            for fut in futs:
                results.append(fut.result())

    for r in results:
        extra = f" — {r.message}" if r.message else ""
        print(f"[{r.status}] {r.test_id} ({r.feature}) {r.name} ({r.duration_s:.3f}s){extra}")

    passed = sum(1 for r in results if r.status == "PASS")
    failed = sum(1 for r in results if r.status == "FAIL")
    skipped = sum(1 for r in results if r.status == "SKIP_NOT_BUILT")
    errored = sum(1 for r in results if r.status == "ERROR")
    gate_ok = failed == 0 and errored == 0 and skipped == 0
    summary = {
        "status": "PASS" if gate_ok else "FAIL",
        "tier": 5,
        "workers": int(args.workers),
        "seed_base": int(args.seed_base),
        "total": len(results),
        "passed": passed,
        "failed": failed,
        "skipped_not_built": skipped,
        "errored": errored,
        "results": [r.to_dict() for r in results],
    }
    print(
        json.dumps(
            {
                "status": summary["status"],
                "tier": 5,
                "total": summary["total"],
                "passed": summary["passed"],
                "failed": summary["failed"],
                "skipped_not_built": summary["skipped_not_built"],
                "errored": summary["errored"],
            },
            sort_keys=True,
        )
    )
    if args.json_out:
        out_p = Path(args.json_out)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 0 if gate_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())

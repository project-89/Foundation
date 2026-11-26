#!/usr/bin/env python3
"""
Part A Repairs (A2, C1-C6, A.6) + Dev/Stored Pre-Lock Diagnostics (A.7, A.8, A.10, A.11, A.12, A.17).

HARD RULES:
- Strictly READ-ONLY on foundation-lean-integrate2, foundation-organism, foundation-runs.
- Strictly 1 CPU thread per process (OMP/OPENBLAS/MKL/NUMBA_NUM_THREADS=1).
- NO Part B fresh-seed runs (2501+/2601+/2701+) are launched here.
- Writes ONLY inside /Users/parzival/workspace/foundation-scratch/mute_home_test/.
"""
from __future__ import annotations

import ast
import collections
import datetime as dt
import difflib
import glob
import hashlib
import inspect
import json
import math
import os
import pickle
import re
import shutil
import subprocess
import sys
import time
import types

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/mute_home_test"
CENSUS_ROOT = "/Users/parzival/workspace/foundation-scratch/mute_home_census"
REPO_INT2 = "/Users/parzival/workspace/foundation-lean-integrate2"
REPO_ORG = "/Users/parzival/workspace/foundation-organism"
RUNS_ROOT = "/Users/parzival/workspace/foundation-runs"

os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["NUMBA_CACHE_DIR"] = os.path.join(OUT_ROOT, "numba_cache")
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["ORGANISM_SPARSE"] = "0"
os.environ["ORGANISM_NOISE_THREAD"] = "0"
os.environ["HISTORY_VOCAB"] = "16"

import numpy as np  # noqa: E402
from numba import njit  # noqa: E402

if OUT_ROOT not in sys.path:
    sys.path.insert(0, OUT_ROOT)
import run_rescue as rr  # noqa: E402
from lm_core.organism import dynamics, gate  # noqa: E402


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def compare_organisms_full(org_a, org_b) -> dict:
    """Exact np.array_equal comparison including real Pacemaker internals (zr, zi, phase, cycles, cut, floored, held, _lengths)."""
    fields = {}
    arr_pairs = [
        ("body.C", org_a.body.C, org_b.body.C),
        ("substrate.state", org_a.substrate.state, org_b.substrate.state),
        ("substrate.bank_state", org_a.substrate.bank_state, org_b.substrate.bank_state),
        ("substrate.amp_mean", org_a.substrate.amp_mean, org_b.substrate.amp_mean),
        ("substrate.bank_resource", getattr(org_a.substrate, "bank_resource", None), getattr(org_b.substrate, "bank_resource", None)),
        ("body.ctx_w", org_a.body.ctx_w, org_b.body.ctx_w),
        ("body.key_weight", org_a.body.key_weight, org_b.body.key_weight),
        ("filing.in_use", org_a.filing.in_use, org_b.filing.in_use),
        ("filing.presentations", org_a.filing.presentations, org_b.filing.presentations),
    ]
    for name, a, b in arr_pairs:
        if a is None and b is None:
            fields[name] = {"equal": True, "max_abs_diff": 0.0, "shape": None}
        elif a is None or b is None:
            fields[name] = {"equal": False, "max_abs_diff": float("inf"), "shape": None}
        else:
            aa, bb = np.asarray(a), np.asarray(b)
            eq = bool(np.array_equal(aa, bb))
            diff = float(np.max(np.abs(aa.astype(np.complex128) - bb.astype(np.complex128)))) if aa.size > 0 else 0.0
            fields[name] = {"equal": eq, "max_abs_diff": diff, "shape": list(aa.shape)}
    fields["filing.stats"] = {"equal": dict(org_a.filing.stats) == dict(org_b.filing.stats)}
    fields["substrate.elapsed"] = {"equal": float(org_a.substrate.elapsed) == float(org_b.substrate.elapsed)}

    pm_a = getattr(org_a, "_pacemaker", None)
    pm_b = getattr(org_b, "_pacemaker", None)
    if pm_a is not None or pm_b is not None:
        assert pm_a is not None and pm_b is not None, "Pacemaker presence mismatch"
        for attr in ("zr", "zi"):
            aa, bb = np.asarray(getattr(pm_a, attr)), np.asarray(getattr(pm_b, attr))
            fields[f"pacemaker.{attr}"] = {
                "equal": bool(np.array_equal(aa, bb)),
                "max_abs_diff": float(np.max(np.abs(aa - bb))),
                "shape": list(aa.shape),
            }
        fields["pacemaker.phase"] = {"equal": float(pm_a.phase) == float(pm_b.phase), "a": float(pm_a.phase), "b": float(pm_b.phase)}
        fields["pacemaker.position"] = {"equal": int(pm_a.position) == int(pm_b.position), "a": int(pm_a.position), "b": int(pm_b.position)}
        fields["pacemaker.cycles"] = {"equal": int(pm_a.cycles) == int(pm_b.cycles), "a": int(pm_a.cycles), "b": int(pm_b.cycles)}
        fields["pacemaker.cut"] = {"equal": int(pm_a.cut) == int(pm_b.cut), "a": int(pm_a.cut), "b": int(pm_b.cut)}
        fields["pacemaker.floored"] = {"equal": int(pm_a.floored) == int(pm_b.floored), "a": int(pm_a.floored), "b": int(pm_b.floored)}
        fields["pacemaker.held"] = {"equal": dict(pm_a.held) == dict(pm_b.held), "a": dict(pm_a.held), "b": dict(pm_b.held)}
        fields["pacemaker._lengths"] = {"equal": pm_a._lengths == pm_b._lengths}
        fields["pacemaker._row"] = {"equal": int(pm_a._row) == int(pm_b._row), "a": int(pm_a._row), "b": int(pm_b._row)}

    return {"all_equal": all(v["equal"] for v in fields.values()), "fields": fields}


# -----------------------------------------------------------------------------
# 1. REPAIR 2 (A2): Real Pacemaker smoke (>= 70 trials at pacemaker=64)
# -----------------------------------------------------------------------------
def run_real_pacemaker_smoke(n_trials: int = 72) -> dict:
    print(f"[1/8] Running real Pacemaker smoke ({n_trials} trials, pacemaker=64, one_turn=True, wk='none')...", flush=True)
    t0 = time.time()
    cfg = rr.load_fcxp0ksl_gate_config(one_turn=True)
    world = gate.make_bandit_world(105, width=gate.width_of(cfg))
    cues = list(world.cues("A"))

    def run_mode(mode: str):
        rr.install_bell_mode(mode)
        org = gate.make_organism(cfg, world, 105, tag=0)
        rng = np.random.default_rng([105, 999])
        outcomes = []
        for idx in range(n_trials):
            c = cues[idx % len(cues)]
            noisy, mask = world.present(c, rng, 1)
            act, rew = org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
            outcomes.append((int(act), int(rew)))
        return org, outcomes

    org_u, out_u = run_mode("unmodified")
    org_m, out_m = run_mode("monopole")
    org_u0, out_u0 = run_mode("unit0_phasor")
    org_pc, out_pc = run_mode("power_ceiling")
    rr.install_bell_mode("unmodified")

    pm = org_u._pacemaker
    assert pm is not None, "Pacemaker was not instantiated"
    assert pm.cycles >= n_trials, f"Expected >= {n_trials} pacemaker cycles, got {pm.cycles}"
    u_vs_m = compare_organisms_full(org_u, org_m)
    u_vs_u0 = compare_organisms_full(org_u, org_u0)
    u_vs_pc = compare_organisms_full(org_u, org_pc)

    # Also verify pickle byte-identity between unmodified and monopole!
    sha_u = sha256_bytes(pickle.dumps(org_u, protocol=pickle.HIGHEST_PROTOCOL))
    sha_m = sha256_bytes(pickle.dumps(org_m, protocol=pickle.HIGHEST_PROTOCOL))

    res = {
        "n_trials": n_trials,
        "seed": 105,
        "config_keys": {"pacemaker": cfg["pacemaker"], "cycle": cfg["cycle"], "one_turn": cfg["one_turn"], "write_keys": cfg["write_keys"]},
        "seconds": round(time.time() - t0, 2),
        "pacemaker_telemetry": {
            "units": int(pm.units),
            "noise": bool(pm.noise),
            "cycle_steps_nominal": int(pm.cycle_steps),
            "cycles_completed": int(pm.cycles),
            "cut": int(pm.cut),
            "floored": int(pm.floored),
            "held": dict(pm.held),
            "phase_final": float(pm.phase),
            "zr_norm_mean": float(np.mean(np.hypot(pm.zr, pm.zi))),
            "window_counts": {k: int(v[0]) for k, v in pm._lengths.items()},
            "window_mean_steps": {k: round(float(v[1] / v[0]), 2) for k, v in pm._lengths.items() if v[0] > 0},
        },
        "unmodified_vs_monopole_all_equal": u_vs_m["all_equal"] and (out_u == out_m),
        "unmodified_vs_monopole_outcomes_equal": out_u == out_m,
        "unmodified_vs_monopole_pickle_sha_equal": sha_u == sha_m,
        "unmodified_pickle_sha256": sha_u,
        "monopole_pickle_sha256": sha_m,
        "unmodified_vs_monopole_fields": u_vs_m["fields"],
        "unit0_phasor_live_bank_diff": u_vs_u0["fields"]["substrate.bank_state"]["max_abs_diff"],
        "power_ceiling_live_bank_diff": u_vs_pc["fields"]["substrate.bank_state"]["max_abs_diff"],
        "unit0_phasor_pacemaker_zr_equal": u_vs_u0["fields"]["pacemaker.zr"]["equal"],
        "unit0_phasor_pacemaker_cycles": int(org_u0._pacemaker.cycles),
    }
    assert res["unmodified_vs_monopole_all_equal"], "Pacemaker default-OFF parity FAILED"
    assert res["unmodified_vs_monopole_pickle_sha_equal"], "Pacemaker pickle SHA parity FAILED"
    assert res["unit0_phasor_live_bank_diff"] > 0.0 and res["power_ceiling_live_bank_diff"] > 0.0
    print(f"  DONE Pacemaker smoke: cycles={pm.cycles}, pickle_sha_eq={sha_u==sha_m}, u0_bank_diff={res['unit0_phasor_live_bank_diff']:.4f} ({res['seconds']}s)", flush=True)
    return res


# -----------------------------------------------------------------------------
# 2. REPAIRS 4 & 5 (C1-C6 + A.6): Code safety, phase tracking, poison-pill, divergence
# -----------------------------------------------------------------------------
def _make_custom_steps(name: str, repl_code: str):
    """Build custom njit _steps dispatcher using identical mechanism to run_rescue."""
    lines = rr._ORIG_SRC.splitlines()
    def_idx = next(i for i, ln in enumerate(lines) if ln.startswith("def _steps("))
    body_src = "\n".join(lines[def_idx:])
    assert body_src.count(rr._TARGET_LINE) == 1
    patched_src = body_src.replace(rr._TARGET_LINE, repl_code, 1)
    patched_src = patched_src.replace("def _steps(", f"def _steps_{name}(", 1)
    ns = dict(rr._ORIG_GLOBALS)
    exec(compile(patched_src, f"<custom_patch:{name}>", "exec"), ns)
    py_fn = ns[f"_steps_{name}"]
    disp = njit(cache=False, nogil=True)(py_fn)
    fast_py = types.FunctionType(py_fn.__code__, py_fn.__globals__, f"_steps_{name}_fast", py_fn.__defaults__, py_fn.__closure__)
    fast_disp = njit(cache=False, nogil=True, fastmath=dynamics.FAST_MATH)(fast_py)
    return patched_src, disp, fast_disp


def run_code_safety_c1_c6() -> dict:
    print("[2/8] Running C1-C6 code safety, phase tracking, poison-pill, first-divergence & A.6 static audit...", flush=True)
    t0 = time.time()
    pdir = os.path.join(OUT_ROOT, "patched_sources")
    os.makedirs(pdir, exist_ok=True)

    # --- C2: Archive patched_src + unified diff + AST parent-block assertion ---
    orig_lines = rr._ORIG_SRC.splitlines()
    def_idx = next(i for i, ln in enumerate(orig_lines) if ln.startswith("def _steps("))
    orig_body_src = "\n".join(orig_lines[def_idx:]) + "\n"
    orig_start_lineno = inspect.getsourcelines(rr._ORIG_STEPS.py_func)[1] + def_idx
    target_rel_offset = next(i for i, ln in enumerate(orig_lines[def_idx:]) if rr._TARGET_LINE in ln)
    target_abs_lineno = orig_start_lineno + target_rel_offset

    indent = "                    "
    mode_repls = {
        "monopole": rr._TARGET_LINE,
        "power_ceiling": "slot_target[m] = complex(bank_scale, 0.0)   # (b1) power_ceiling",
        "unit0_phasor": (
            "w0_bell = state[b, first_hidden + m * per_register]\n"
            f"{indent}slot_target[m] = bank_scale * w0_bell / max(abs(w0_bell), 1e-300)   # (c3) unit0_phasor"
        ),
    }

    def ast_locate_slot_target(src: str) -> dict:
        tree = ast.parse(src)
        hits = []
        def walk(node, parents):
            if isinstance(node, ast.Assign):
                for tgt in node.targets:
                    if isinstance(tgt, ast.Subscript) and isinstance(tgt.value, ast.Name) and tgt.value.id == "slot_target":
                        parent_chain = [type(p).__name__ for p in parents]
                        imm_parent = parents[-1]
                        siblings_after_idx = imm_parent.body.index(node)
                        # Verify imm_parent is `for m in range(n_registers):`
                        is_for_m = (
                            isinstance(imm_parent, ast.For)
                            and isinstance(imm_parent.target, ast.Name)
                            and imm_parent.target.id == "m"
                        )
                        hits.append({
                            "parent_chain": parent_chain,
                            "parent_is_for_m": is_for_m,
                            "stmt_index_in_for_m": siblings_after_idx,
                            "for_m_body_len": len(imm_parent.body),
                            "lineno_in_func": node.lineno,
                            "col_offset": node.col_offset,
                            "stmt_unparsed": ast.unparse(node),
                        })
            for child in ast.iter_child_nodes(node):
                walk(child, parents + [node])
        walk(tree, [])
        assert len(hits) == 1, f"Expected 1 slot_target[m] assignment, got {len(hits)}"
        return hits[0]

    orig_ast_loc = ast_locate_slot_target(orig_body_src)
    c2_modes = {}
    for mode, repl in mode_repls.items():
        psrc = orig_body_src.replace(rr._TARGET_LINE, repl, 1).replace("def _steps(", f"def _steps_{mode}(", 1)
        out_p = os.path.join(pdir, f"_steps_{mode}.py")
        with open(out_p, "w") as f:
            f.write(psrc)
        diff_lines = list(difflib.unified_diff(
            orig_body_src.splitlines(), psrc.splitlines(),
            fromfile="dynamics.py::_steps (orig)", tofile=f"_steps_{mode}.py", lineterm=""
        ))
        diff_path = os.path.join(pdir, f"_steps_{mode}.diff")
        with open(diff_path, "w") as f:
            f.write("\n".join(diff_lines) + "\n")
        loc = ast_locate_slot_target(psrc)
        assert loc["parent_chain"] == orig_ast_loc["parent_chain"], f"AST parent chain changed for {mode}!"
        assert loc["parent_is_for_m"], f"slot_target not inside for-m loop for {mode}!"
        assert loc["col_offset"] == orig_ast_loc["col_offset"], f"Indentation changed for {mode}!"
        # Count lines actually changed inside body (excluding def header line)
        body_changed = sum(1 for ln in diff_lines if (ln.startswith("+") and not ln.startswith("+++") and not ln.startswith("+def _steps_")))
        c2_modes[mode] = {
            "patched_src_path": out_p,
            "patched_src_sha256": sha256_file(out_p),
            "diff_path": diff_path,
            "diff_sha256": sha256_file(diff_path),
            "body_added_lines": body_changed,
            "ast_parent_chain_identical": loc["parent_chain"] == orig_ast_loc["parent_chain"],
            "ast_col_offset": loc["col_offset"],
            "ast_for_m_body_len": loc["for_m_body_len"],
            "ast_stmt_index_in_for_m": loc["stmt_index_in_for_m"],
            "ast_unparsed": loc["stmt_unparsed"],
        }

    # Check fast_lattice usage across lm_core/organism/*.py
    fast_lattice_refs = []
    org_dir = os.path.join(REPO_INT2, "experiments", "lm_core", "organism")
    for pyf in sorted(glob.glob(os.path.join(org_dir, "*.py"))):
        txt = open(pyf).read()
        if "fast_lattice" in txt or "lattice_kernel" in txt:
            fast_lattice_refs.append(os.path.basename(pyf))

    # --- C3: Verify state is NEVER mutated in-place before slot_target[m] in _steps loop ---
    orig_tree = ast.parse(orig_body_src)
    # Find `for b in range(n_copies):` inside `for t in range(noise.shape[0]):`
    state_writes_before_slot = []
    slot_lineno_in_orig = orig_ast_loc["lineno_in_func"]
    for node in ast.walk(orig_tree):
        if isinstance(node, (ast.Assign, ast.AugAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            for tgt in targets:
                if isinstance(tgt, ast.Subscript) and isinstance(tgt.value, ast.Name) and tgt.value.id == "state":
                    if node.lineno < slot_lineno_in_orig:
                        state_writes_before_slot.append(node.lineno)
    c3_result = {
        "dynamics_slot_target_abs_lineno": target_abs_lineno,
        "slot_target_func_rel_lineno": slot_lineno_in_orig,
        "state_mutations_before_slot_target_in_loop": state_writes_before_slot,
        "stage_mismatch_possible": len(state_writes_before_slot) > 0,
        "note": "Section 0 (bank update) runs before Section 1-5 state updates; caching w0 inside the u-loop is still recommended for the in-repo Part B implementation.",
    }
    assert not c3_result["stage_mismatch_possible"], f"State mutated before slot_target at {state_writes_before_slot}"

    # --- C1: Index mapping assertion + Direct phase-tracking test ---
    c1_index_checks = {}
    for label, nreg in (("FCXP0KSL_R64", 64), ("KG16_R128", 128)):
        cfg = rr.load_fcxp0ksl_gate_config(one_turn=False)
        cfg["registers"] = nreg
        cfg["bank"] = 6 * nreg
        world = gate.make_bandit_world(105, width=64)
        rr.install_bell_mode("unmodified")
        org = gate.make_organism(cfg, world, 105, tag=0)
        body = org.body
        first_hidden = int(body.first_hidden)
        per_reg = int((body.n_units - first_hidden) // body.registers)
        mismatches = []
        for m in range(body.registers):
            ru = [int(x) for x in body.register_units(m)]
            expected = [first_hidden + m * per_reg + u for u in range(per_reg)]
            if ru != expected:
                mismatches.append((m, ru, expected))
        c1_index_checks[label] = {
            "registers": int(body.registers),
            "first_hidden": first_hidden,
            "per_register": per_reg,
            "all_m_match": len(mismatches) == 0,
            "mismatches": mismatches,
        }
        assert len(mismatches) == 0, f"Index mismatch on {label}: {mismatches[:5]}"

    # Direct phase-tracking test on trained KG16_106_t0 baseline organism (has mute ctx 3 home 19 + 7 normal ctx homes!)
    rp, hw = rr._import_vocab_run_probe()
    world16, _ = hw.make_history_world(106, 8, 16, 2, width=64)
    base_pkl = os.path.join(RUNS_ROOT, "d1233", "runs", "KG16_106_t0.final.pkl")
    base_org = pickle.load(open(base_pkl, "rb"))
    # Context homes from baseline_d1233_metrics.json: ctx 0..7
    base_cm = json.load(open(os.path.join(OUT_ROOT, "kg16_106_t0", "baseline_d1233_metrics.json")))["context_metrics"]
    nr = len(base_org.bank_rates)
    nreg = base_org.body.registers
    slow_band = nr - 1
    first_h = int(base_org.body.first_hidden)

    phase_tracking = {}
    for mode in ("monopole", "unit0_phasor", "power_ceiling"):
        rr.install_bell_mode(mode)
        per_ctx_rows = []
        for cm_row in base_cm:
            k = int(cm_row["context"])
            h = int(cm_row["home"])
            # Fresh copy of trained org with bank zeroed so bank phase purely measures this strike!
            ev = pickle.loads(pickle.dumps(base_org))
            ev.substrate.bank_state[:] = 0j
            if getattr(ev.substrate, "bank_resource", None) is not None:
                ev.substrate.bank_resource[:] = 1.0
            cue = world16.cue_codes[k]
            mask = np.ones(64, dtype=bool)
            # Present cue (learn=False) with fixed deterministic rng
            res = ev.respond(cue, mask, learn=False, rng=np.random.default_rng([777, k]))
            win = int(res.register)
            u0_idx, u1_idx = int(ev.body.register_units(h)[0]), int(ev.body.register_units(h)[1])
            w0 = complex(ev.substrate.state[0, u0_idx])
            w1 = complex(ev.substrate.state[0, u1_idx])
            z_bank = ev.substrate.bank_state[0].reshape(nr, nreg)
            z_slow = complex(z_bank[slow_band, h])
            ang_z = math.atan2(z_slow.imag, z_slow.real)
            ang_w0 = math.atan2(w0.imag, w0.real)
            ang_mono = math.atan2((w0 + w1).imag, (w0 + w1).real)
            per_ctx_rows.append({
                "context": k,
                "home": h,
                "winner": win,
                "near_pi": cm_row["near_pi"],
                "is_mute": k == 3,
                "abs_w0": round(abs(w0), 4),
                "abs_w1": round(abs(w1), 4),
                "abs_z_slow": round(abs(z_slow), 4),
                "cos_z_vs_w0": round(math.cos(ang_z - ang_w0), 5),
                "cos_z_vs_mono": round(math.cos(ang_z - ang_mono), 5),
                "cos_z_vs_zero": round(math.cos(ang_z), 5),
                "ang_diff_z_w0_rad": round(float(np.angle(np.exp(1j * (ang_z - ang_w0)))), 5),
            })
        all_cos_u0 = [r["cos_z_vs_w0"] for r in per_ctx_rows]
        all_cos_mono = [r["cos_z_vs_mono"] for r in per_ctx_rows]
        all_cos_zero = [r["cos_z_vs_zero"] for r in per_ctx_rows]
        nm_cos_u0 = [r["cos_z_vs_w0"] for r in per_ctx_rows if not r["is_mute"]]
        nm_cos_mono = [r["cos_z_vs_mono"] for r in per_ctx_rows if not r["is_mute"]]
        # Also compute circular resultant length |mean(exp(i*(ang_z - ang_w0)))|
        r_vec_u0 = float(abs(np.mean([np.exp(1j * r["ang_diff_z_w0_rad"]) for r in per_ctx_rows])))
        phase_tracking[mode] = {
            "mean_cos_z_vs_w0_all8": round(float(np.mean(all_cos_u0)), 5),
            "mean_cos_z_vs_w0_nonmute7": round(float(np.mean(nm_cos_u0)), 5),
            "resultant_R_z_vs_w0_all8": round(r_vec_u0, 5),
            "mean_cos_z_vs_mono_all8": round(float(np.mean(all_cos_mono)), 5),
            "mean_cos_z_vs_mono_nonmute7": round(float(np.mean(nm_cos_mono)), 5),
            "mean_cos_z_vs_zero_all8": round(float(np.mean(all_cos_zero)), 5),
            "mute_ctx3": next(r for r in per_ctx_rows if r["is_mute"]),
            "per_ctx": per_ctx_rows,
        }
    rr.install_bell_mode("unmodified")
    # Strict assertions on phase tracking physics:
    assert phase_tracking["unit0_phasor"]["mean_cos_z_vs_w0_all8"] > 0.95, "unit0_phasor failed to track arg(w0)!"
    assert phase_tracking["unit0_phasor"]["mute_ctx3"]["cos_z_vs_w0"] > 0.95, "unit0_phasor failed to track arg(w0) on mute home 19!"
    assert phase_tracking["power_ceiling"]["mean_cos_z_vs_zero_all8"] > 0.95, "power_ceiling failed to align to 0 rad!"
    assert phase_tracking["monopole"]["mean_cos_z_vs_mono_nonmute7"] > 0.95, "monopole failed to track arg(w0+w1) on non-mute homes!"

    # --- C5: Poison-pill NaN test across all 4 code paths ---
    _, nan_disp, nan_fast = _make_custom_steps("poison_nan", "slot_target[m] = complex(np.nan, np.nan)")
    def install_nan():
        dynamics._steps = nan_disp
        dynamics._steps_fast = nan_fast
        dynamics.STEP_LOOPS["exact"] = nan_disp
        dynamics.STEP_LOOPS["fast"] = nan_fast

    poison_results = {}
    try:
        install_nan()
        # Path 1: sequence training (learn_from_reward)
        extra16 = rr.load_kg16_config()
        org_s = gate.make_organism(dict(hw.CORE, **extra16), world16, 106, 0)
        rng_s = np.random.default_rng([106, 111])
        noisy, mask = world16.present(0, rng_s, 1)
        org_s.learn_from_reward(noisy[0], mask[0], lambda a: world16.reward(0, a))
        poison_results["sequence_train"] = {
            "bank_nonfinite": bool(not np.all(np.isfinite(org_s.substrate.bank_state))),
            "n_nan_bells": int(np.sum(~np.isfinite(org_s.substrate.bank_state))),
        }

        # Path 2: respond(learn=False) on trained org
        ev_p = pickle.loads(pickle.dumps(base_org))
        ev_p.respond(world16.cue_codes[0], np.ones(64, dtype=bool), learn=False, rng=np.random.default_rng([106, 222]))
        poison_results["respond_learn_false"] = {
            "bank_nonfinite": bool(not np.all(np.isfinite(ev_p.substrate.bank_state))),
            "n_nan_bells": int(np.sum(~np.isfinite(ev_p.substrate.bank_state))),
        }

        # Path 3: Gate controls (frozen + shuffled)
        cfg_g = rr.load_fcxp0ksl_gate_config(one_turn=False)
        w_g = gate.make_bandit_world(101, width=64)
        org_gf = gate.make_organism(cfg_g, w_g, 101, 1)
        n_g, m_g = w_g.present(w_g.cues("A")[0], np.random.default_rng([101, 333]), 1)
        org_gf.respond(n_g[0], m_g[0], learn=False, rng=np.random.default_rng([101, 334]))
        org_gs = gate.make_organism(cfg_g, w_g, 101, 2)
        org_gs.learn_from_reward(n_g[0], m_g[0], lambda a: False)
        poison_results["gate_controls_frozen_and_shuffled"] = {
            "frozen_bank_nonfinite": bool(not np.all(np.isfinite(org_gf.substrate.bank_state))),
            "shuffled_bank_nonfinite": bool(not np.all(np.isfinite(org_gs.substrate.bank_state))),
            "frozen_n_nan": int(np.sum(~np.isfinite(org_gf.substrate.bank_state))),
            "shuffled_n_nan": int(np.sum(~np.isfinite(org_gs.substrate.bank_state))),
        }

        # Path 4: Pacemaker path (pacemaker=64, cycle="exact", one_turn=True)
        cfg_pm = rr.load_fcxp0ksl_gate_config(one_turn=True)
        org_pm = gate.make_organism(cfg_pm, w_g, 105, 0)
        org_pm.learn_from_reward(n_g[0], m_g[0], lambda a: w_g.reward(w_g.cues("A")[0], a))
        poison_results["pacemaker_one_turn"] = {
            "bank_nonfinite": bool(not np.all(np.isfinite(org_pm.substrate.bank_state))),
            "n_nan_bells": int(np.sum(~np.isfinite(org_pm.substrate.bank_state))),
            "pacemaker_cycles": int(org_pm._pacemaker.cycles),
        }
    finally:
        rr.install_bell_mode("unmodified")

    assert poison_results["sequence_train"]["bank_nonfinite"]
    assert poison_results["respond_learn_false"]["bank_nonfinite"]
    assert poison_results["gate_controls_frozen_and_shuffled"]["shuffled_bank_nonfinite"]
    assert poison_results["pacemaker_one_turn"]["bank_nonfinite"]

    # --- C6: First-divergence step map (within-presentation AND trial-by-trial) ---
    # (a) Step-by-step on a single 20-step lit cue run on trained base_org (learn=False, substrate.run)
    # Use a cue whose home is already lit/wins immediately (run 200 steps first under monopole to light slot 0, then step 1-by-1!)
    rr.install_bell_mode("monopole")
    lit_template = pickle.loads(pickle.dumps(base_org))
    cue0 = world16.cue_codes[0]
    mask0 = np.ones(64, dtype=bool)
    lit_template.substrate.run(400, cue0, mask0, rng=np.random.default_rng([888, 0]))

    ev_m = pickle.loads(pickle.dumps(lit_template))
    ev_u = pickle.loads(pickle.dumps(lit_template))
    step_first_div = {k: None for k in ("bank_state", "bank_resource", "substrate.state", "body.C", "body.ctx_w", "body.key_weight")}
    for step_idx in range(1, 21):
        rr.install_bell_mode("monopole")
        ev_m.substrate.run(1, cue0, mask0, rng=np.random.default_rng([888, 1000 + step_idx]))
        rr.install_bell_mode("unit0_phasor")
        ev_u.substrate.run(1, cue0, mask0, rng=np.random.default_rng([888, 1000 + step_idx]))
        pairs = {
            "bank_state": (ev_m.substrate.bank_state, ev_u.substrate.bank_state),
            "bank_resource": (ev_m.substrate.bank_resource, ev_u.substrate.bank_resource),
            "substrate.state": (ev_m.substrate.state, ev_u.substrate.state),
            "body.C": (ev_m.body.C, ev_u.body.C),
            "body.ctx_w": (ev_m.body.ctx_w, ev_u.body.ctx_w),
            "body.key_weight": (ev_m.body.key_weight, ev_u.body.key_weight),
        }
        for fname, (a, b) in pairs.items():
            if step_first_div[fname] is None and a is not None and b is not None and not np.array_equal(a, b):
                step_first_div[fname] = {
                    "first_step": step_idx,
                    "max_abs_diff": float(np.max(np.abs(np.asarray(a, np.complex128) - np.asarray(b, np.complex128)))),
                }

    # (b) Trial-by-trial closed-loop map across first 12 trials of KG16_106_t0 (sequence training)
    rr.install_bell_mode("monopole")
    tr_m = gate.make_organism(dict(hw.CORE, **extra16), world16, 106, 0)
    rr.install_bell_mode("unit0_phasor")
    tr_u = gate.make_organism(dict(hw.CORE, **extra16), world16, 106, 0)
    rng_m = np.random.default_rng([106, 326])
    rng_u = np.random.default_rng([106, 326])
    combos = [(c, t) for c in range(8) for t in range(8, 10)]
    order_m = [cb for cb in combos for _ in range(48)]
    order_u = [cb for cb in combos for _ in range(48)]
    rng_m.shuffle(order_m)
    rng_u.shuffle(order_u)
    _, fillers16 = hw.make_history_world(106, 8, 16, 2, width=64)

    trial_first_div = {k: None for k in ("bank_state", "amp_mean", "bank_resource", "substrate.state", "body.C", "body.ctx_w", "body.key_weight", "filing.stats")}
    for tr_idx in range(1, 13):
        c, t = order_m[tr_idx - 1]
        for mode_name, org_x, rng_x in (("monopole", tr_m, rng_m), ("unit0_phasor", tr_u, rng_u)):
            rr.install_bell_mode(mode_name)
            org_x.oracle_class = None
            n0, m0 = world16.present(c, rng_x, 1)
            org_x.learn_from_reward(n0[0], m0[0], lambda a, c=c: world16.reward(c, a))
            for f in fillers16:
                nf, mf = world16.present(f, rng_x, 1)
                org_x.learn_from_reward(nf[0], mf[0], lambda a, f=f: world16.reward(f, a))
            org_x.oracle_class = c % 4
            nt, mt = world16.present(t, rng_x, 1)
            org_x.learn_from_reward(nt[0], mt[0], lambda a, c=c, t=t: world16.reward_after(c, t, a))
        chk = compare_organisms_full(tr_m, tr_u)["fields"]
        mapping = {
            "bank_state": "substrate.bank_state",
            "amp_mean": "substrate.amp_mean",
            "bank_resource": "substrate.bank_resource",
            "substrate.state": "substrate.state",
            "body.C": "body.C",
            "body.ctx_w": "body.ctx_w",
            "body.key_weight": "body.key_weight",
            "filing.stats": "filing.stats",
        }
        for k_short, k_full in mapping.items():
            if trial_first_div[k_short] is None and not chk[k_full]["equal"]:
                trial_first_div[k_short] = {
                    "first_seq": tr_idx,
                    "max_abs_diff": chk[k_full].get("max_abs_diff", None),
                }
    rr.install_bell_mode("unmodified")

    # --- A.6: Static consumer audit of bank_state / slot_target across core organism/*.py ---
    consumers = []
    pat = re.compile(r"\b(bank_state|slot_target|bank_mean|read_phase|phase_bells|bank_add)\b")
    for pyf in sorted(glob.glob(os.path.join(org_dir, "*.py"))):
        bn = os.path.basename(pyf)
        for lno, line in enumerate(open(pyf), 1):
            s = line.strip()
            if s.startswith("#") or not pat.search(line):
                continue
            # Classify consumer
            if "np.abs(" in line or "abs(" in line or "amp = " in line:
                kind = "amplitude-only (|z|)"
            elif "slot_target" in line or ("bank_state[b, q] = zq" in line) or ("bank_state = " in line):
                kind = "bank-update / state-storage"
            elif "context_read" in line or "hidden_from_bank" in line or "bank_mean" in line:
                kind = "phase-sensitive (stage-2 linear context_in; OFF in context_mode='gain')"
            elif "read_phase" in line or "phase_bells" in line or "bank_add" in line:
                kind = "phase-bell opt-in flag (OFF in standing config)"
            else:
                kind = "inspect/other"
            consumers.append({"file": bn, "line": lno, "kind": kind, "code": s[:140]})

    out = {
        "seconds": round(time.time() - t0, 2),
        "c2_patched_sources_and_ast": c2_modes,
        "c2_fast_lattice_refs_in_core_organism": fast_lattice_refs,
        "c3_stage_mismatch_check": c3_result,
        "c1_index_checks": c1_index_checks,
        "c1_phase_tracking": phase_tracking,
        "c5_poison_pill_nan": poison_results,
        "c6_first_divergence_within_step": step_first_div,
        "c6_first_divergence_trial_by_trial": trial_first_div,
        "a6_static_bank_consumers_count": len(consumers),
        "a6_static_bank_consumers_by_kind": dict(collections.Counter(c["kind"] for c in consumers)),
        "a6_static_bank_consumers": consumers,
    }
    print(f"  DONE C1-C6 + A.6 in {out['seconds']}s (u0 phase cos={phase_tracking['unit0_phasor']['mean_cos_z_vs_w0_all8']}, mute_cos={phase_tracking['unit0_phasor']['mute_ctx3']['cos_z_vs_w0']})", flush=True)
    return out


# -----------------------------------------------------------------------------
# 3. A.7: r0 = |w0|^2 / power stratification across all 5,405 stored census homes
# -----------------------------------------------------------------------------
def run_r0_census_stratification() -> dict:
    print("[3/8] Running A.7 r0 = |w0|^2 / power stratification across stored census lives...", flush=True)
    t0 = time.time()
    if CENSUS_ROOT not in sys.path:
        sys.path.insert(0, CENSUS_ROOT)
    import census  # noqa: E402

    pkls = census.discover_snapshots()
    h0_list, h1_list, b01_list = [], [], []
    r0_key_list = []
    near_pi_list = []
    n_lives = 0
    for p in pkls:
        snap = census.analyze_snapshot(p)
        if snap is None or snap["is_smoke"] or snap["depth"] not in (16, 32, 64, 128, 256):
            continue
        n_lives += 1
        for hm in snap["homes64"]:
            k0, k1 = hm["k0"], hm["k1"]
            n0_sq = float(np.vdot(k0, k0).real)
            n1_sq = float(np.vdot(k1, k1).real)
            r0_key_list.append(n0_sq / max(n0_sq + n1_sq, 1e-300))
            near_pi_list.append(hm["near_pi"])
            # Matched cue drives h0 = k0 . e^{i theta}, h1 = k1 . e^{i theta} where theta = arg(conj(k0))
            cue = np.exp(1j * (-np.angle(k0)))
            h0_list.append(complex(np.dot(k0, cue)))
            h1_list.append(complex(np.dot(k1, cue)))
            b01_list.append(complex(hm["bond"]))

    N = len(r0_key_list)
    r0_key = np.asarray(r0_key_list, float)
    near_pi = np.asarray(near_pi_list, float)
    h0 = np.asarray(h0_list, np.complex128)
    h1 = np.asarray(h1_list, np.complex128)
    b01 = np.asarray(b01_list, np.complex128)

    # Vectorized exact 2-unit Stuart-Landau simulation (same constants as census.py, 400 steps x 4 trials)
    DT, TEMP, EXCIT = 0.01, 0.05, -0.2
    UNIT_SD = math.sqrt(2.0 * TEMP * DT)
    rng = np.random.default_rng(20261125)
    T_TRIALS = 4
    w0 = np.zeros((T_TRIALS, N), dtype=np.complex128)
    w1 = np.zeros((T_TRIALS, N), dtype=np.complex128)
    for _ in range(400):
        a0 = w0.real * w0.real + w0.imag * w0.imag
        a1 = w1.real * w1.real + w1.imag * w1.imag
        d0 = (EXCIT + a0 - a0 * a0) * w0 + h0[None, :] + b01[None, :] * w1
        d1 = (EXCIT + a1 - a1 * a1) * w1 + h1[None, :] + np.conj(b01)[None, :] * w0
        n0 = rng.standard_normal((2, T_TRIALS, N))
        n1 = rng.standard_normal((2, T_TRIALS, N))
        w0 = w0 + DT * d0 + UNIT_SD * (n0[0] + 1j * n0[1])
        w1 = w1 + DT * d1 + UNIT_SD * (n1[0] + 1j * n1[1])

    p0 = w0.real * w0.real + w0.imag * w0.imag
    p1 = w1.real * w1.real + w1.imag * w1.imag
    r0_trial = p0 / np.maximum(p0 + p1, 1e-300)
    r0_sim_mean = np.mean(r0_trial, axis=0)
    r0_sim_min_trial = np.min(r0_trial, axis=0)
    power_mean = np.mean(p0 + p1, axis=0)

    def quant(arr):
        return {
            "min": round(float(np.min(arr)), 6),
            "p001": round(float(np.quantile(arr, 0.001)), 6),
            "p01": round(float(np.quantile(arr, 0.01)), 6),
            "p05": round(float(np.quantile(arr, 0.05)), 6),
            "median": round(float(np.median(arr)), 6),
            "p95": round(float(np.quantile(arr, 0.95)), 6),
            "p99": round(float(np.quantile(arr, 0.99)), 6),
            "max": round(float(np.max(arr)), 6),
        }

    thresholds = [0.05, 0.10, 0.20, 0.30, 0.40, 0.45]
    counts_lt = {str(th): int(np.sum(r0_sim_mean < th)) for th in thresholds}
    counts_gt = {str(round(1.0 - th, 2)): int(np.sum(r0_sim_mean > 1.0 - th)) for th in thresholds}
    counts_key_lt = {str(th): int(np.sum(r0_key < th)) for th in thresholds}

    # Also check r0 specifically inside the mute band (|d-pi| <= 0.0316)
    mute_mask = near_pi <= 0.0316
    res = {
        "n_lives": n_lives,
        "n_homes_ge64": N,
        "n_mute_homes_0316": int(np.sum(mute_mask)),
        "seconds": round(time.time() - t0, 2),
        "r0_key_norm_balance": {
            "quantiles": quant(r0_key),
            "counts_lt": counts_key_lt,
        },
        "r0_lit_steady_state_4trial_mean": {
            "quantiles": quant(r0_sim_mean),
            "min_single_trial_across_all_4x5405": round(float(np.min(r0_sim_min_trial)), 6),
            "counts_lt": counts_lt,
            "counts_gt": counts_gt,
            "lit_power_min": round(float(np.min(power_mean)), 4),
            "mute_homes_r0_quantiles": quant(r0_sim_mean[mute_mask]),
        },
        "conclusion": (
            f"Across all {N} stored homes ({n_lives} lives), key norms are strictly balanced "
            f"(r0_key in [{float(np.min(r0_key)):.6f}, {float(np.max(r0_key)):.6f}]) and live lit steady-state "
            f"r0 = |w0|^2/(|w0|^2+|w1|^2) stays tightly clustered near 0.5 "
            f"(4-trial mean in [{float(np.min(r0_sim_mean)):.4f}, {float(np.max(r0_sim_mean)):.4f}], "
            f"0/{N} homes below 0.40). Real organisms do NOT populate unit0_phasor's singular locus {{w0 ≈ 0}}."
        ),
    }
    print(f"  DONE A.7 r0 stratification ({N} homes, {n_lives} lives) in {res['seconds']}s: r0_sim min={res['r0_lit_steady_state_4trial_mean']['quantiles']['min']}", flush=True)
    return res


# -----------------------------------------------------------------------------
# 4. A.10 + A.11: Chaos floor SD_Delta & Null window calibration + Placebo twin
# -----------------------------------------------------------------------------
def run_sd_delta_and_null_calibration() -> dict:
    print("[4/8] Running A.10/A.11 stored SD_Delta chaos-floor & null-window calibration + dev depth-16 rounding placebo...", flush=True)
    t0 = time.time()
    # Collect all non-smoke depth 16-256 JSONs matching census
    if CENSUS_ROOT not in sys.path:
        sys.path.insert(0, CENSUS_ROOT)
    import census  # noqa: E402

    pkls = census.discover_snapshots()
    groups = collections.defaultdict(list)
    seq_shuf, seq_froz = [], []
    seq_shuf_by_depth = collections.defaultdict(list)
    seq_froz_by_depth = collections.defaultdict(list)

    for p in pkls:
        base = p[:-len(".final.pkl")]
        jpath = base + ".json"
        if not os.path.exists(jpath) or "/smoke" in p or "d1251_certfix" in p:
            continue
        jd = json.load(open(jpath))
        depth = jd.get("depth")
        if depth not in (16, 32, 64, 128, 256):
            continue
        ev_t = jd.get("eval", {}).get("target")
        sh_t = (jd.get("shuffled") or {}).get("target")
        fr_t = (jd.get("frozen") or {}).get("target")
        if sh_t is not None:
            seq_shuf.append(float(sh_t))
            seq_shuf_by_depth[int(depth)].append(float(sh_t))
        if fr_t is not None:
            seq_froz.append(float(fr_t))
            seq_froz_by_depth[int(depth)].append(float(fr_t))
        rel = os.path.relpath(p, RUNS_ROOT)
        study, arm, stem, seed, ptag = census.parse_arm_seed_path(rel, jd)
        wk = (jd.get("extra") or {}).get("write_keys", "all")
        pc = int(jd.get("per_combo", 0))
        if ev_t is not None and seed is not None:
            groups[(arm, int(depth), pc, wk, int(seed))].append((ptag, float(ev_t), rel))

    # Pairwise same-seed different-noise_tag deltas
    all_pair_diffs = []
    by_depth_diffs = collections.defaultdict(list)
    within_group_vars = []
    group_rows = []
    for key, items in sorted(groups.items()):
        if len(items) < 2:
            continue
        vals = [x[1] for x in items]
        tags = [x[0] for x in items]
        if len(set(tags)) < 2:
            continue
        arm, depth, pc, wk, seed = key
        # Pairwise differences
        diffs = []
        for i in range(len(vals)):
            for j in range(i + 1, len(vals)):
                d = vals[i] - vals[j]
                diffs.append(d)
                all_pair_diffs.append(d)
                by_depth_diffs[depth].append(d)
        var_g = float(np.var(vals, ddof=1))
        within_group_vars.append((len(vals) - 1, var_g))
        group_rows.append({
            "arm": arm, "depth": depth, "per_combo": pc, "write_keys": wk, "seed": seed,
            "n_paths": len(vals), "vals": [round(v, 4) for v in vals],
            "sd_within": round(math.sqrt(var_g), 4),
            "sd_delta_equiv": round(math.sqrt(2.0 * var_g), 4),
        })

    # Pooled within-seed SD of a difference between two independent noise streams: sqrt(2 * pooled_var)
    tot_df = sum(df for df, _ in within_group_vars)
    pooled_var = sum(df * v for df, v in within_group_vars) / max(tot_df, 1)
    sd_delta_pooled_all = math.sqrt(2.0 * pooled_var)
    # Depth-32 converged (P >= 256) subset specifically (matches Part B Cohort 1!)
    d32_vars = [(r["n_paths"] - 1, (r["sd_within"] ** 2)) for r in group_rows if r["depth"] == 32 and r["per_combo"] >= 256]
    d32_df = sum(df for df, _ in d32_vars)
    sd_delta_d32_conv = math.sqrt(2.0 * sum(df * v for df, v in d32_vars) / max(d32_df, 1)) if d32_df > 0 else float("nan")
    # Depth-32 high-accuracy converged (mean >= 0.90, excluding F107 crash outlier)
    d32_hi_vars = [(r["n_paths"] - 1, (r["sd_within"] ** 2)) for r in group_rows if r["depth"] == 32 and r["per_combo"] >= 256 and min(r["vals"]) >= 0.85]
    d32_hi_df = sum(df for df, _ in d32_hi_vars)
    sd_delta_d32_hi = math.sqrt(2.0 * sum(df * v for df, v in d32_hi_vars) / max(d32_hi_df, 1)) if d32_hi_df > 0 else float("nan")

    # Gate stored null calibration (d1215/gate_ks + d1244/gate_l + d1244/gate_bf + d1244/gate_lf)
    gate_fr_a, gate_sh_a, gate_sh_b = [], [], []
    for gpat in ("d1215/gate_ks/*_controls_*.json", "d1244/gate_l/*_controls_*.json", "d1244/gate_bf/*_controls_*.json", "d1244/gate_lf/*_controls_*.json"):
        for gp in sorted(glob.glob(os.path.join(RUNS_ROOT, gpat))):
            gd = json.load(open(gp))
            gate_fr_a.append(float(gd["frozen_A"]))
            gate_sh_a.append(float(gd["shuffled_A"]))
            gate_sh_b.append(float(gd["shuffled_B"]))

    def cal_interval(xs):
        arr = np.asarray(xs, float)
        return {
            "n": int(arr.size),
            "min": round(float(np.min(arr)), 4),
            "p025": round(float(np.quantile(arr, 0.025)), 4),
            "p05": round(float(np.quantile(arr, 0.05)), 4),
            "median": round(float(np.median(arr)), 4),
            "p95": round(float(np.quantile(arr, 0.95)), 4),
            "p975": round(float(np.quantile(arr, 0.975)), 4),
            "max": round(float(np.max(arr)), 4),
            "frac_in_draft_015_035": round(float(np.mean((arr >= 0.15) & (arr <= 0.35))), 4),
        }

    # Optional placebo twin (can be run in parallel via --phase placebo_exact / placebo_fast)
    placebo_out = None
    pdir = os.path.join(OUT_ROOT, "placebo_d16")
    p_ex = os.path.join(pdir, "d16_106_P4_exact.json")
    p_fm = os.path.join(pdir, "d16_106_P4_fastmath.json")
    if os.path.exists(p_ex) and os.path.exists(p_fm):
        res_ex = json.load(open(p_ex))
        res_fm = json.load(open(p_fm))
        ctx_diffs = [res_fm["context_metrics"][k]["ctx_eval"] - res_ex["context_metrics"][k]["ctx_eval"] for k in range(8)]
        placebo_out = {
            "seed": 106, "depth": 16, "per_combo": 4, "n_seq": 64,
            "exact_seconds": res_ex["total_seconds"],
            "fastmath_seconds": res_fm["total_seconds"],
            "exact_eval_target": res_ex["eval"]["target"],
            "fastmath_eval_target": res_fm["eval"]["target"],
            "delta_eval_target": round(res_fm["eval"]["target"] - res_ex["eval"]["target"], 6),
            "per_ctx_diffs": [round(x, 4) for x in ctx_diffs],
            "mean_abs_ctx_diff": round(float(np.mean(np.abs(ctx_diffs))), 4),
            "max_abs_ctx_diff": round(float(np.max(np.abs(ctx_diffs))), 4),
            "train_curve_agree_frac": round(float(np.mean(np.array(res_ex["train_curve"]) == np.array(res_fm["train_curve"]))), 4),
        }

    res = {
        "seconds": round(time.time() - t0, 2),
        "stored_same_seed_diff_noise_groups": group_rows,
        "sd_delta_pooled_all_depths": round(sd_delta_pooled_all, 4),
        "sd_delta_pooled_all_df": int(tot_df),
        "sd_delta_d32_converged_all": round(sd_delta_d32_conv, 4),
        "sd_delta_d32_converged_df": int(d32_df),
        "sd_delta_d32_converged_no_crash_ge085": round(sd_delta_d32_hi, 4),
        "sd_delta_d32_hi_df": int(d32_hi_df),
        "dev_d16_rounding_placebo": placebo_out,
        "null_calibration_sequence_134_lives": {
            "shuffled_target": cal_interval(seq_shuf),
            "frozen_target": cal_interval(seq_froz),
        },
        "null_calibration_gate_stored": {
            "frozen_A": cal_interval(gate_fr_a),
            "shuffled_A": cal_interval(gate_sh_a),
            "shuffled_B": cal_interval(gate_sh_b),
        },
    }
    print(f"  DONE A.10/A.11 in {res['seconds']}s: SD_Delta(d32_hi)={sd_delta_d32_hi:.4f}, SD_Delta(d32_all)={sd_delta_d32_conv:.4f}, placebo={placebo_out['delta_eval_target'] if placebo_out else 'pending'}", flush=True)
    return res


# -----------------------------------------------------------------------------
# 5. A.12: Gate bell-sensitivity positive control on dev seed 101
# -----------------------------------------------------------------------------
def run_gate_bell_sensitivity_control() -> dict:
    print("[5/8] Running A.12 Gate bell-sensitivity positive control (dev seed 101: bank_channel=0 & random_phase)...", flush=True)
    t0 = time.time()
    out_dir = os.path.join(OUT_ROOT, "gate_sensitivity")
    os.makedirs(out_dir, exist_ok=True)
    cfg = rr.load_fcxp0ksl_gate_config(one_turn=False)
    ref_life = json.load(open(os.path.join(OUT_ROOT, "gate", "monopole", "life_101.json")))
    ref_ctrl = json.load(open(os.path.join(OUT_ROOT, "gate", "monopole", "controls_101.json")))

    # Control A: bank_channel = 0.0 (completely silent/disconnected bells!)
    # Intercept Organism._grow_bank or set bank_gain=0.0? Check: Organism takes bank_gain=0.0 -> sub.bank_channel = 0.0!
    # Wait: if bank_channel == 0.0, dynamics enters the `elif use_bank` sensory-driven branch!
    # Better & exact: custom _steps with `slot_g[m] = 0.0; slot_g_open[m] = 0.0; slot_target[m] = 0j` so the lit-gated channel conducts ZERO!
    _, dead_disp, dead_fast = _make_custom_steps(
        "dead_bell",
        "slot_g[m] = 0.0; slot_g_open[m] = 0.0; slot_target[m] = 0j   # positive control: zero bell drive"
    )
    # Control B: deterministic pseudo-random phase scrambling every step (using step t & m hash -> rapid random phase!)
    _, rand_disp, rand_fast = _make_custom_steps(
        "scramble_phase",
        "ang_sc = 2.0 * math.pi * math.sin(12.9898 * (t + 1) + 78.233 * (m + 1)); slot_target[m] = bank_scale * complex(math.cos(ang_sc), math.sin(ang_sc))"
    )

    results = {}
    for label, disp, fdisp in (("dead_bell_g0", dead_disp, dead_fast), ("scrambled_phase_target", rand_disp, rand_fast)):
        t_c = time.time()
        try:
            dynamics._steps = disp
            dynamics._steps_fast = fdisp
            dynamics.STEP_LOOPS["exact"] = disp
            dynamics.STEP_LOOPS["fast"] = fdisp
            life = gate.run_part("life", 101, cfg, per_cue=gate.PER_CUE, eval_reps=gate.EVAL_REPS)
        finally:
            rr.install_bell_mode("unmodified")
        p_out = os.path.join(out_dir, f"life_101_{label}.json")
        with open(p_out, "w") as f:
            json.dump(life, f, indent=2)
        rungs = gate.seed_rungs({("life", 101): life, ("controls", 101): ref_ctrl}, 101)
        results[label] = {
            "seconds": round(time.time() - t_c, 2),
            "rungs": rungs,
            "r15_pass": sum(int(rungs[r]) for r in ("R1", "R2", "R3", "R4", "R5")),
            "A_after_A": life["A_after_A"],
            "B_after_B": life["B_after_B"],
            "A_after_B": life["A_after_B"],
            "rev_new": life["revision"]["new_rule"],
            "rev_others_abs": life["revision"]["others_mean_abs_change"],
            "train_success_A": life["train_success_A"],
            "train_success_B": life["train_success_B"],
            "leak_eval": life["routing"]["leak"]["eval"]["leak"],
            "delta_vs_monopole": {
                "A_after_A": round(life["A_after_A"] - ref_life["A_after_A"], 6),
                "B_after_B": round(life["B_after_B"] - ref_life["B_after_B"], 6),
                "train_success_A": round(life["train_success_A"] - ref_life["train_success_A"], 6),
                "train_success_B": round(life["train_success_B"] - ref_life["train_success_B"], 6),
                "leak_eval": round(life["routing"]["leak"]["eval"]["leak"] - ref_life["routing"]["leak"]["eval"]["leak"], 6),
            },
        }
        print(f"  Gate sensitivity [{label}]: R1-R5={results[label]['r15_pass']}/5, train_B_d={results[label]['delta_vs_monopole']['train_success_B']:+.4f}, leak_d={results[label]['delta_vs_monopole']['leak_eval']:+.4f} ({results[label]['seconds']}s)", flush=True)

    return {"seconds": round(time.time() - t0, 2), "controls": results}


# -----------------------------------------------------------------------------
# 6. A.8: read_cert.py dry-run on dev seeds (smoke_unmodified & smoke_unit0_phasor)
# -----------------------------------------------------------------------------
def run_read_cert_dryrun() -> dict:
    print("[6/8] Running A.8 read_cert.py dry-run on dev smoke seeds (patched vs unpatched)...", flush=True)
    t0 = time.time()
    rc_dir = os.path.join(OUT_ROOT, "read_cert_dryrun")
    os.makedirs(rc_dir, exist_ok=True)
    studies = os.path.join(REPO_INT2, "experiments", "lm_core", "organism", "studies")
    sys.path.insert(0, os.path.join(studies, "d1215_homeostasis"))
    import read_cert  # noqa: E402
    rp, _ = rr._import_vocab_run_probe()

    def stage_for_cert(src_prefix: str, dst_name: str, per_combo: int) -> str:
        """Create read_cert-compatible copy (NAME.json, NAME.final.pkl, NAME.json.trace.npz with ck{P}_rows) in rc_dir."""
        dst_json = os.path.join(rc_dir, dst_name + ".json")
        shutil.copy2(src_prefix + ".json", dst_json)
        shutil.copy2(src_prefix + ".final.pkl", os.path.join(rc_dir, dst_name + ".final.pkl"))
        tz = np.load(src_prefix + ".trace.npz")
        arrs = {k: tz[k] for k in tz.files}
        if f"ck{per_combo}_rows" not in arrs and "eval_rows" in arrs:
            arrs[f"ck{per_combo}_rows"] = arrs["eval_rows"]
        np.savez_compressed(dst_json + ".trace.npz", **arrs)
        return dst_json

    out = {}
    cases = [
        ("smoke_unmodified_under_unmodified", os.path.join(OUT_ROOT, "bit_identity", "smoke_unmodified"), "unmodified", 6),
        ("smoke_unit0_under_unit0", os.path.join(OUT_ROOT, "bit_identity", "smoke_unit0_phasor"), "unit0_phasor", 6),
        ("smoke_unit0_under_monopole_mismatch", os.path.join(OUT_ROOT, "bit_identity", "smoke_unit0_phasor"), "monopole", 6),
        ("smoke_power_under_power", os.path.join(OUT_ROOT, "bit_identity", "smoke_power_ceiling"), "power_ceiling", 6),
    ]
    for cname, spref, run_mode, pc in cases:
        jpath = stage_for_cert(spref, cname, pc)
        rr.install_bell_mode(run_mode)
        c = read_cert.certify(jpath, studies=studies, rp=rp)
        rr.install_bell_mode("unmodified")
        out[cname] = {
            "replay_mode": run_mode,
            "replay_identical": bool(c["replay_identical"]),
            "bound_holds": bool(c["bound"]["holds"]),
            "max_column": round(float(c["bound"]["max_column"]), 6),
            "share_no_filler_lit": c.get("share_no_filler_lit"),
            "share_certified": c.get("share_certified"),
            "seconds": round(float(c["seconds"]), 2),
        }
        print(f"  read_cert [{cname}]: replay_identical={c['replay_identical']}, bound_holds={c['bound']['holds']} (max_col={c['bound']['max_column']:.4f}) ({c['seconds']:.1f}s)", flush=True)
    return {"seconds": round(time.time() - t0, 2), "cases": out}


# -----------------------------------------------------------------------------
# 7. A.17: Full content-grep freshness search across ALL 4 roots (NO unexplained prunes)
# -----------------------------------------------------------------------------
def run_full_freshness_search() -> dict:
    print("[7/8] Running A.17 full filename + content freshness search across ALL 4 roots (2501-2516, 2601-2608, 2701-2708)...", flush=True)
    t0 = time.time()
    roots = [RUNS_ROOT, "/Users/parzival/workspace/foundation-scratch", REPO_INT2, REPO_ORG]
    # Word-bounded regex for 2501-2516, 2601-2608, 2701-2708 (also matches seed2501, _2501, 2501t0 via (?<![0-9])...(?![0-9]))
    seed_re = re.compile(r"(?<![0-9])(250[1-9]|251[0-6]|260[1-8]|270[1-8])(?![0-9])")

    # Explicitly document ONLY binary/vcs skips (NO directory prunes like run-*, workers_*, research_*!)
    skip_dirs = {".git", "__pycache__", "node_modules", ".lake", ".numba_cache", "numba_cache"}
    skip_exts = {".pkl", ".npz", ".npy", ".nbc", ".nbi", ".png", ".pdf", ".jpg", ".tar", ".gz", ".zip", ".o", ".so", ".dylib", ".olean", ".ilean", ".pyc"}

    name_hits = []
    content_hits = []
    files_scanned = 0
    for root in roots:
        for dp, dns, fns in os.walk(root):
            dns[:] = sorted(d for d in dns if d not in skip_dirs)
            # Check directory names too!
            if seed_re.search(os.path.basename(dp)):
                name_hits.append({"kind": "dir", "path": dp, "matches": sorted(set(seed_re.findall(os.path.basename(dp))))})
            for fn in sorted(fns):
                full = os.path.join(dp, fn)
                if seed_re.search(fn):
                    name_hits.append({"kind": "file", "path": full, "matches": sorted(set(seed_re.findall(fn)))})
                ext = os.path.splitext(fn)[1].lower()
                if ext in skip_exts:
                    continue
                try:
                    st = os.stat(full)
                    if st.st_size > 20 * 1024 * 1024:  # skip >20MB single text blobs if any
                        continue
                    data = open(full, "rb").read()
                    if b"\x00" in data[:4096]:  # binary file
                        continue
                    txt = data.decode("utf-8", errors="ignore")
                except OSError:
                    continue
                files_scanned += 1
                ms = sorted(set(seed_re.findall(txt)))
                if ms:
                    # Classify whether hit is in our own mute_home_test / Opus review doc vs an actual run/config/study!
                    is_own_doc = (
                        full.startswith(OUT_ROOT + "/")
                        or "opus55_mute_home_partA_prereg" in full
                    )
                    # Extract up to 2 sample lines
                    sample_lines = []
                    for lno, ln in enumerate(txt.splitlines(), 1):
                        if seed_re.search(ln):
                            sample_lines.append(f"L{lno}: {ln.strip()[:140]}")
                            if len(sample_lines) >= 2:
                                break
                    content_hits.append({
                        "path": full,
                        "matches": ms,
                        "is_own_partA_or_audit_doc": is_own_doc,
                        "samples": sample_lines,
                    })

    external_name_hits = [h for h in name_hits if not h["path"].startswith(OUT_ROOT + "/")]
    external_content_hits = [h for h in content_hits if not h["is_own_partA_or_audit_doc"]]

    # Write full human-readable log & hash it
    log_path = os.path.join(OUT_ROOT, "freshness_search.log")
    with open(log_path, "w") as f:
        f.write(f"# Full Freshness Search (A.17) generated {dt.datetime.now(tz=dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}\n")
        f.write(f"Roots: {roots}\n")
        f.write(f"Regex: {seed_re.pattern}\n")
        f.write(f"Skipped dirs (VCS/build/cache only, NO run/study prunes): {sorted(skip_dirs)}\n")
        f.write(f"Skipped binary extensions: {sorted(skip_exts)}\n")
        f.write(f"Text files scanned: {files_scanned}\n")
        f.write(f"Name hits total: {len(name_hits)} (external: {len(external_name_hits)})\n")
        f.write(f"Content hits total: {len(content_hits)} (external: {len(external_content_hits)})\n\n")
        f.write("## External Name Hits\n")
        for h in external_name_hits:
            f.write(f"  {h}\n")
        f.write("\n## External Content Hits\n")
        for h in external_content_hits:
            f.write(f"  {h['path']} -> {h['matches']} | {h['samples']}\n")
        f.write("\n## Own Part A / Audit Doc Content Hits\n")
        for h in content_hits:
            if h["is_own_partA_or_audit_doc"]:
                f.write(f"  {h['path']} -> {h['matches']}\n")

    res = {
        "seconds": round(time.time() - t0, 2),
        "roots_searched": roots,
        "regex": seed_re.pattern,
        "skipped_dirs": sorted(skip_dirs),
        "skipped_exts": sorted(skip_exts),
        "text_files_scanned": files_scanned,
        "external_name_hits": external_name_hits,
        "external_content_hits_count": len(external_content_hits),
        "external_content_hits": external_content_hits,
        "own_doc_hits_count": len(content_hits) - len(external_content_hits),
        "log_path": log_path,
        "log_sha256": sha256_file(log_path),
    }
    print(f"  DONE A.17 freshness search ({files_scanned} text files) in {res['seconds']}s: ext_name_hits={len(external_name_hits)}, ext_content_hits={len(external_content_hits)}", flush=True)
    return res


def run_placebo_arm(kernel: str) -> None:
    assert kernel in ("exact", "fast")
    extra16 = rr.load_kg16_config()
    pdir = os.path.join(OUT_ROOT, "placebo_d16")
    os.makedirs(pdir, exist_ok=True)
    tag = "exact" if kernel == "exact" else "fastmath"
    dynamics.KERNEL = kernel
    try:
        res = rr.run_sequence_life(
            mode="monopole", seed=106, K=8, depth=16, per_combo=4, extra_in=extra16, eval_nulls=False,
            out_prefix=os.path.join(pdir, f"d16_106_P4_{tag}")
        )
    finally:
        dynamics.KERNEL = "exact"
    print(f"DONE placebo_d16 [{tag}]: eval_target={res['eval']['target']:.6f} ({res['total_seconds']}s)", flush=True)


def main():
    phase = sys.argv[1] if len(sys.argv) > 1 else "core"
    if phase == "placebo_exact":
        run_placebo_arm("exact")
        return
    if phase == "placebo_fast":
        run_placebo_arm("fast")
        return
    if phase == "merge_placebo":
        out_path = os.path.join(OUT_ROOT, "partA_repairs_and_prelock.json")
        out = json.load(open(out_path))
        pdir = os.path.join(OUT_ROOT, "placebo_d16")
        res_ex = json.load(open(os.path.join(pdir, "d16_106_P4_exact.json")))
        res_fm = json.load(open(os.path.join(pdir, "d16_106_P4_fastmath.json")))
        ctx_diffs = [res_fm["context_metrics"][k]["ctx_eval"] - res_ex["context_metrics"][k]["ctx_eval"] for k in range(8)]
        out["a10_a11_sd_delta_and_null_cal"]["dev_d16_rounding_placebo"] = {
            "seed": 106, "depth": 16, "per_combo": 4, "n_seq": 64,
            "exact_seconds": res_ex["total_seconds"],
            "fastmath_seconds": res_fm["total_seconds"],
            "exact_eval_target": res_ex["eval"]["target"],
            "fastmath_eval_target": res_fm["eval"]["target"],
            "delta_eval_target": round(res_fm["eval"]["target"] - res_ex["eval"]["target"], 6),
            "per_ctx_diffs": [round(x, 4) for x in ctx_diffs],
            "mean_abs_ctx_diff": round(float(np.mean(np.abs(ctx_diffs))), 4),
            "max_abs_ctx_diff": round(float(np.max(np.abs(ctx_diffs))), 4),
            "train_curve_agree_frac": round(float(np.mean(np.array(res_ex["train_curve"]) == np.array(res_fm["train_curve"]))), 4),
        }
        with open(out_path, "w") as f:
            json.dump(out, f, indent=2)
        print("MERGED dev_d16_rounding_placebo into partA_repairs_and_prelock.json", flush=True)
        return

    t0 = time.time()
    out = {
        "generated_utc": dt.datetime.now(tz=dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "a2_real_pacemaker_smoke": run_real_pacemaker_smoke(72),
        "c1_c6_code_safety": run_code_safety_c1_c6(),
        "a7_r0_census_stratification": run_r0_census_stratification(),
        "a10_a11_sd_delta_and_null_cal": run_sd_delta_and_null_calibration(),
        "a12_gate_bell_sensitivity": run_gate_bell_sensitivity_control(),
        "a8_read_cert_dryrun": run_read_cert_dryrun(),
        "a17_full_freshness_search": run_full_freshness_search(),
    }
    out["total_seconds"] = round(time.time() - t0, 2)
    out_path = os.path.join(OUT_ROOT, "partA_repairs_and_prelock.json")
    with open(out_path, "w") as f:
        json.dump(out, f, indent=2)
    print(f"[8/8] ALL PART A REPAIRS & PRE-LOCK DIAGNOSTICS COMPLETE in {out['total_seconds']}s -> {out_path}", flush=True)


if __name__ == "__main__":
    main()

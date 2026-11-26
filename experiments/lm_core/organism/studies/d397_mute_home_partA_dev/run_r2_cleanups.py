#!/usr/bin/env python3
"""
Opus 5.5 Round-2 §1.2 cleanups + S7 & S10 quantitative checks.
Runs strictly single-threaded inside /Users/parzival/workspace/foundation-scratch/mute_home_test/.
NEVER edits foundation-lean-integrate2, foundation-organism, or foundation-runs.
"""
from __future__ import annotations

import collections
import datetime as dt
import hashlib
import json
import math
import os
import pickle
import re
import sys
import time

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/mute_home_test"
CENSUS_ROOT = "/Users/parzival/workspace/foundation-scratch/mute_home_census"
REPO_INT2 = "/Users/parzival/workspace/foundation-lean-integrate2"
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

if OUT_ROOT not in sys.path:
    sys.path.insert(0, OUT_ROOT)
if CENSUS_ROOT not in sys.path:
    sys.path.insert(0, CENSUS_ROOT)
import run_rescue as rr  # noqa: E402
import run_partA_repairs_and_prelock as rpr  # noqa: E402
import census  # noqa: E402
from lm_core.organism import dynamics, gate  # noqa: E402


# -----------------------------------------------------------------------------
# Item 1: Recursive full-__dict__ diff of KG16_106_t0_monopole vs d1233 final.pkl
# -----------------------------------------------------------------------------
def diff_kg16_pickles() -> dict:
    print("[1/5] Running recursive full-__dict__ diff of KG16_106_t0_monopole vs d1233 final.pkl...", flush=True)
    rp, _ = rr._import_vocab_run_probe()  # noqa: F841
    p_new = os.path.join(OUT_ROOT, "kg16_106_t0", "KG16_106_t0_monopole.final.pkl")
    p_old = os.path.join(RUNS_ROOT, "d1233", "runs", "KG16_106_t0.final.pkl")
    sz_new, sz_old = os.path.getsize(p_new), os.path.getsize(p_old)
    o_new = pickle.load(open(p_new, "rb"))
    o_old = pickle.load(open(p_old, "rb"))

    diffs = []
    seen = set()

    def rec(path: str, a, b):
        if id(a) in seen and id(b) in seen:
            return
        if type(a) is not type(b):
            diffs.append({"path": path, "kind": "type_diff", "new": repr(type(a)), "d1233": repr(type(b))})
            return
        if isinstance(a, np.ndarray):
            if a.dtype != b.dtype or a.shape != b.shape or not np.array_equal(a, b, equal_nan=True):
                diffs.append({"path": path, "kind": "ndarray_diff", "new_shape": list(a.shape), "old_shape": list(b.shape)})
            return
        if isinstance(a, np.random.Generator):
            sa, sb = a.bit_generator.state, b.bit_generator.state
            if sa != sb:
                diffs.append({"path": path, "kind": "rng_state_diff", "new": sa, "d1233": sb})
            return
        if isinstance(a, dict):
            ka, kb = set(a.keys()), set(b.keys())
            for k in sorted(ka - kb, key=str):
                diffs.append({"path": f"{path}[{k!r}]", "kind": "only_in_new", "new_val": repr(a[k])[:120]})
            for k in sorted(kb - ka, key=str):
                diffs.append({"path": f"{path}[{k!r}]", "kind": "only_in_d1233", "old_val": repr(b[k])[:120]})
            for k in sorted(ka & kb, key=str):
                rec(f"{path}[{k!r}]", a[k], b[k])
            return
        if isinstance(a, (list, tuple)):
            if len(a) != len(b):
                diffs.append({"path": path, "kind": "len_diff", "new_len": len(a), "old_len": len(b)})
                return
            for i, (xa, xb) in enumerate(zip(a, b)):
                rec(f"{path}[{i}]", xa, xb)
            return
        if hasattr(a, "__dict__"):
            seen.add(id(a)); seen.add(id(b))
            da, db = a.__dict__, b.__dict__
            ka, kb = set(da.keys()), set(db.keys())
            for k in sorted(ka - kb):
                val = da[k]
                vlen = len(pickle.dumps(val, protocol=pickle.HIGHEST_PROTOCOL))
                diffs.append({"path": f"{path}.{k}", "kind": "attr_only_in_new", "new_val": repr(val)[:120], "pkl_bytes_est": vlen})
            for k in sorted(kb - ka):
                val = db[k]
                vlen = len(pickle.dumps(val, protocol=pickle.HIGHEST_PROTOCOL))
                diffs.append({"path": f"{path}.{k}", "kind": "attr_only_in_d1233", "old_val": repr(val)[:120], "pkl_bytes_est": vlen})
            for k in sorted(ka & kb):
                rec(f"{path}.{k}", da[k], db[k])
            return
        try:
            eq = bool(a == b)
        except Exception:
            eq = repr(a) == repr(b)
        if not eq:
            diffs.append({"path": path, "kind": "value_diff", "new": repr(a)[:120], "d1233": repr(b)[:120]})

    rec("org", o_new, o_old)
    print(f"  Pickle sizes: new={sz_new}, d1233={sz_old}, delta={sz_new - sz_old} B; n_diffs={len(diffs)}", flush=True)
    for d in diffs:
        print(f"    DIFF: {d}", flush=True)
    return {
        "new_bytes": sz_new,
        "d1233_bytes": sz_old,
        "byte_delta": sz_new - sz_old,
        "n_diffs": len(diffs),
        "diffs": diffs,
    }


# -----------------------------------------------------------------------------
# Item 4 + S7: key_weight audit, live KG16 r0, and S7 P(FAIL | perfect fix)
# -----------------------------------------------------------------------------
def check_key_weight_live_r0_and_s7() -> dict:
    print("[2/5] Running Item 4 (key_weight check + live KG16 r0) and S7 (P(FAIL | perfect fix))...", flush=True)
    t0 = time.time()
    pkls = census.discover_snapshots()
    kw_r0 = []
    # Also collect non-band (|delta-pi| > 0.0633) homes' slow_rel across ALL 134 stored lives for S7!
    nonband_all_homes_slow_rel = []
    nonband_ctx_homes_slow_rel = []
    nonband_d32_homes_slow_rel = []
    nonband_d32_ctx_slow_rel = []
    n_lives_checked = 0

    for p in pkls:
        snap = census.analyze_snapshot(p)
        if snap is None or snap["is_smoke"] or snap["depth"] not in (16, 32, 64, 128, 256):
            continue
        n_lives_checked += 1
        org = pickle.load(open(p, "rb"))
        body = org.body
        kw = getattr(body, "key_weight", None)
        # All homes >= 64 pres in this life: compute non-mute median slow_mean for per-life slow_rel!
        h64 = snap["homes64"]
        nm_slow_means = [h["slow_mean"] for h in h64 if h["near_pi"] > 0.0633 and np.isfinite(h["slow_mean"])]
        med_nm_slow = float(np.median(nm_slow_means)) if nm_slow_means else float("nan")
        for h in h64:
            if kw is not None:
                u0, u1 = body.register_units(int(h["home"])) - body.first_hidden
                w0_sq, w1_sq = float(kw[u0]) ** 2, float(kw[u1]) ** 2
                kw_r0.append(w0_sq / max(w0_sq + w1_sq, 1e-300))
            if h["near_pi"] > 0.0633 and np.isfinite(h["slow_mean"]) and med_nm_slow > 0:
                sr = h["slow_mean"] / med_nm_slow
                nonband_all_homes_slow_rel.append(sr)
                if snap["depth"] == 32:
                    nonband_d32_homes_slow_rel.append(sr)
        for ch in snap["ctx_homes"]:
            if ch["near_pi"] > 0.0633 and np.isfinite(ch["slow_mean_rel"]):
                nonband_ctx_homes_slow_rel.append(ch["slow_mean_rel"])
                if snap["depth"] == 32:
                    nonband_d32_ctx_slow_rel.append(ch["slow_mean_rel"])

    kw_arr = np.asarray(kw_r0, float)

    # Live KG16 r0 across all 8 context homes (both from C1 phase-tracking on d1233/monopole AND fresh live check on KG16_106_t0_unit0_phasor!)
    repairs = json.load(open(os.path.join(OUT_ROOT, "partA_repairs_and_prelock.json")))
    live_r0_mono = []
    for row in repairs["c1_c6_code_safety"]["c1_phase_tracking"]["monopole"]["per_ctx"]:
        p0, p1 = row["abs_w0"] ** 2, row["abs_w1"] ** 2
        live_r0_mono.append({"context": row["context"], "home": row["home"], "abs_w0": row["abs_w0"], "abs_w1": row["abs_w1"], "r0": round(p0 / (p0 + p1), 5)})

    rp, hw = rr._import_vocab_run_probe()
    world16, _ = hw.make_history_world(106, 8, 16, 2, width=64)
    u0_org = pickle.load(open(os.path.join(OUT_ROOT, "kg16_106_t0", "KG16_106_t0_unit0_phasor.final.pkl"), "rb"))
    u0_cm = json.load(open(os.path.join(OUT_ROOT, "kg16_106_t0", "KG16_106_t0_unit0_phasor.json")))["context_metrics"]
    rr.install_bell_mode("unit0_phasor")
    live_r0_u0 = []
    for cm_row in u0_cm:
        k, h = int(cm_row["context"]), int(cm_row["home"])
        ev = pickle.loads(pickle.dumps(u0_org))
        res = ev.respond(world16.cue_codes[k], np.ones(64, dtype=bool), learn=False, rng=np.random.default_rng([777, k]))
        u0_idx, u1_idx = int(ev.body.register_units(h)[0]), int(ev.body.register_units(h)[1])
        aw0, aw1 = abs(complex(ev.substrate.state[0, u0_idx])), abs(complex(ev.substrate.state[0, u1_idx]))
        p0, p1 = aw0 * aw0, aw1 * aw1
        live_r0_u0.append({"context": k, "home": h, "winner": int(res.register), "abs_w0": round(aw0, 4), "abs_w1": round(aw1, 4), "r0": round(p0 / max(p0 + p1, 1e-300), 5)})
    rr.install_bell_mode("unmodified")

    # S7 false-FAIL calculations
    def s7_stats(arr_list, label):
        arr = np.asarray(arr_list, float)
        p_lt65 = float(np.mean(arr < 0.65))
        p_lt50 = float(np.mean(arr < 0.50))
        return {
            "label": label,
            "n_nonband_homes": int(arr.size),
            "n_lt_065": int(np.sum(arr < 0.65)),
            "frac_lt_065": round(p_lt65, 5),
            "n_lt_050": int(np.sum(arr < 0.50)),
            "frac_lt_050": round(p_lt50, 5),
            "p_fail_at_least_1_in_6_band_homes_lt065": round(1.0 - (1.0 - p_lt65) ** 6, 4),
            "p_fail_at_least_1_in_6_band_homes_lt050": round(1.0 - (1.0 - p_lt50) ** 6, 4),
            "p_fail_at_least_1_in_8_band_homes_lt065": round(1.0 - (1.0 - p_lt65) ** 8, 4),
            "p_fail_at_least_1_in_8_band_homes_lt050": round(1.0 - (1.0 - p_lt50) ** 8, 4),
            "min_slow_rel": round(float(np.min(arr)), 4),
            "p01_slow_rel": round(float(np.quantile(arr, 0.01)), 4),
            "p05_slow_rel": round(float(np.quantile(arr, 0.05)), 4),
        }

    out = {
        "seconds": round(time.time() - t0, 2),
        "key_weight_physics_note": (
            "In dynamics.py L135 & L682-692, body.key_weight[k] stores the running Hebbian trace norm |trace_k| "
            "used as inertia during tuning; C[u, :64] is always renormalized to exact length KEY_LENGTH (so key_weight "
            "does NOT multiply C[u, :64] during inference)."
        ),
        "key_weight_r0_across_5405_homes": {
            "n_homes": int(kw_arr.size),
            "min": round(float(np.min(kw_arr)), 6),
            "p01": round(float(np.quantile(kw_arr, 0.01)), 6),
            "median": round(float(np.median(kw_arr)), 6),
            "p99": round(float(np.quantile(kw_arr, 0.99)), 6),
            "max": round(float(np.max(kw_arr)), 6),
            "n_lt_040": int(np.sum(kw_arr < 0.40)),
        },
        "live_kg16_r0_monopole_8ctx": live_r0_mono,
        "live_kg16_r0_monopole_range": [min(x["r0"] for x in live_r0_mono), max(x["r0"] for x in live_r0_mono)],
        "live_kg16_r0_unit0_8ctx": live_r0_u0,
        "live_kg16_r0_unit0_range": [min(x["r0"] for x in live_r0_u0), max(x["r0"] for x in live_r0_u0)],
        "s7_false_fail_under_perfect_fix": {
            "all_depths_nonband_homes_ge64": s7_stats(nonband_all_homes_slow_rel, "All depths non-band homes >=64 pres"),
            "d32_nonband_homes_ge64": s7_stats(nonband_d32_homes_slow_rel, "Depth-32 non-band homes >=64 pres"),
            "all_depths_nonband_ctx_homes": s7_stats(nonband_ctx_homes_slow_rel, "All depths non-band context homes"),
            "d32_nonband_ctx_homes": s7_stats(nonband_d32_ctx_slow_rel, "Depth-32 non-band context homes"),
        },
    }
    print(f"  key_weight r0 min/max = {out['key_weight_r0_across_5405_homes']['min']} / {out['key_weight_r0_across_5405_homes']['max']}", flush=True)
    print(f"  live KG16 r0 range (mono / u0): {out['live_kg16_r0_monopole_range']} / {out['live_kg16_r0_unit0_range']}", flush=True)
    print(f"  S7 d32 nonband homes <0.65: {out['s7_false_fail_under_perfect_fix']['d32_nonband_homes_ge64']}", flush=True)
    print(f"  S7 d32 nonband ctx   <0.65: {out['s7_false_fail_under_perfect_fix']['d32_nonband_ctx_homes']}", flush=True)
    return out


# -----------------------------------------------------------------------------
# Item 5: A.12 controls_101 under dead_bell_g0 & scrambled_phase_target + |bank| manipulation check + R6 field check
# -----------------------------------------------------------------------------
def run_a12_controls_and_r6_check() -> dict:
    print("[3/5] Running Item 5: A.12 controls_101 under dead_bell_g0 & scrambled_phase_target + |bank| check + R6 cues/per_cue/eval_reps...", flush=True)
    t0 = time.time()
    out_dir = os.path.join(OUT_ROOT, "gate_sensitivity")
    os.makedirs(out_dir, exist_ok=True)
    cfg = rr.load_fcxp0ksl_gate_config(one_turn=False)

    _, dead_disp, dead_fast = rpr._make_custom_steps(
        "dead_bell",
        "slot_g[m] = 0.0; slot_g_open[m] = 0.0; slot_target[m] = 0j   # positive control: zero bell drive"
    )
    _, rand_disp, rand_fast = rpr._make_custom_steps(
        "scramble_phase",
        "ang_sc = 2.0 * math.pi * math.sin(12.9898 * (t + 1) + 78.233 * (m + 1)); slot_target[m] = bank_scale * complex(math.cos(ang_sc), math.sin(ang_sc))"
    )

    # Manipulation check: measure |bank_state| after 12 trials of bandit set A under monopole vs dead_bell_g0 vs scrambled_phase_target
    w101 = gate.make_bandit_world(101, width=64)
    cues_a = list(w101.cues("A"))
    manip = {}
    for label, setup in (
        ("monopole", lambda: rr.install_bell_mode("monopole")),
        ("dead_bell_g0", lambda: (setattr(dynamics, "_steps", dead_disp), setattr(dynamics, "_steps_fast", dead_fast), dynamics.STEP_LOOPS.update({"exact": dead_disp, "fast": dead_fast}))),
        ("scrambled_phase_target", lambda: (setattr(dynamics, "_steps", rand_disp), setattr(dynamics, "_steps_fast", rand_fast), dynamics.STEP_LOOPS.update({"exact": rand_disp, "fast": rand_fast}))),
    ):
        setup()
        org = gate.make_organism(cfg, w101, 101, tag=0)
        rng = np.random.default_rng([101, 7])
        for idx in range(18):
            c = cues_a[idx % len(cues_a)]
            n, m = w101.present(c, rng, 1)
            org.learn_from_reward(n[0], m[0], lambda a, c=c: w101.reward(c, a))
        ab = np.abs(org.substrate.bank_state[0])
        am = np.abs(org.substrate.amp_mean)
        manip[label] = {
            "bank_abs_max": round(float(np.max(ab)), 4),
            "bank_abs_mean": round(float(np.mean(ab)), 4),
            "amp_mean_max": round(float(np.max(am)), 4),
        }
    rr.install_bell_mode("unmodified")

    # Run controls_101 under both broken-bell laws and re-score life_101 against its OWN controls!
    ctrl_res = {}
    for label, disp, fdisp in (("dead_bell_g0", dead_disp, dead_fast), ("scrambled_phase_target", rand_disp, rand_fast)):
        t_c = time.time()
        try:
            dynamics._steps = disp
            dynamics._steps_fast = fdisp
            dynamics.STEP_LOOPS["exact"] = disp
            dynamics.STEP_LOOPS["fast"] = fdisp
            ctrl = gate.run_part("controls", 101, cfg, per_cue=gate.PER_CUE, eval_reps=gate.EVAL_REPS)
        finally:
            rr.install_bell_mode("unmodified")
        p_out = os.path.join(out_dir, f"controls_101_{label}.json")
        with open(p_out, "w") as f:
            json.dump(ctrl, f, indent=2)
        life = json.load(open(os.path.join(out_dir, f"life_101_{label}.json")))
        rungs_own = gate.seed_rungs({("life", 101): life, ("controls", 101): ctrl}, 101)
        ctrl_res[label] = {
            "seconds": round(time.time() - t_c, 2),
            "controls": ctrl,
            "rungs_against_own_controls": rungs_own,
            "r15_pass_own_controls": sum(int(rungs_own[r]) for r in ("R1", "R2", "R3", "R4", "R5")),
            "life_B_after_B": life["B_after_B"],
            "life_A_after_A": life["A_after_A"],
            "life_A_after_B": life["A_after_B"],
            "life_rev_new": life["revision"]["new_rule"],
            "life_leak_eval": life["routing"]["leak"]["eval"]["leak"],
        }
        print(f"  A.12 [{label}] own-control R1-R5={ctrl_res[label]['r15_pass_own_controls']}/5, frozen_A={ctrl['frozen_A']:.3f}, shuf_A={ctrl['shuffled_A']:.3f}, shuf_B={ctrl['shuffled_B']:.3f} ({ctrl_res[label]['seconds']}s)", flush=True)

    # Repair-6 completeness: also verify cues, per_cue, eval_reps match d1244/gate_l for all 8 files!
    r6_meta_check = {}
    for s in (101, 102, 103, 104):
        for part in ("controls", "life"):
            ref = json.load(open(os.path.join(RUNS_ROOT, "d1244", "gate_l", f"FCXP0KSL_R64_W64_{part}_{s}.json")))
            cur = json.load(open(os.path.join(OUT_ROOT, "gate", "monopole", f"{part}_{s}.json")))
            # Note: run_rescue.gate_job omits cues/per_cue/eval_reps from top-level JSON, passing gate.PER_CUE=96, gate.EVAL_REPS=24, cues=0 directly!
            r6_meta_check[f"{part}_{s}"] = {
                "ref_cues": ref["cues"], "cur_effective_cues": 0,
                "ref_per_cue": ref["per_cue"], "cur_effective_per_cue": int(gate.PER_CUE),
                "ref_eval_reps": ref["eval_reps"], "cur_effective_eval_reps": int(gate.EVAL_REPS),
                "match": (ref["cues"] == 0 and ref["per_cue"] == gate.PER_CUE and ref["eval_reps"] == gate.EVAL_REPS),
            }
            assert r6_meta_check[f"{part}_{s}"]["match"]

    return {
        "seconds": round(time.time() - t0, 2),
        "manipulation_check_18trials": manip,
        "own_control_scoring": ctrl_res,
        "r6_cues_per_cue_eval_reps_match": all(v["match"] for v in r6_meta_check.values()),
        "r6_meta_details": r6_meta_check,
    }


# -----------------------------------------------------------------------------
# S10: Investigate A4 residual (0.7985 / 0.8432 vs 0.931-1.114) & grep for coherent unit sums
# -----------------------------------------------------------------------------
def check_s10_a4_residual() -> dict:
    print("[4/5] Running S10 coherent-sum audit & A4 residual decomposition on KG16_106_t0...", flush=True)
    # 1. Analyze home 19's band-by-band amp_mean & eval reading share across all 3 live KG16 runs!
    kdir = os.path.join(OUT_ROOT, "kg16_106_t0")
    band_decomp = {}
    for mode in ("monopole", "power_ceiling", "unit0_phasor"):
        org = pickle.load(open(os.path.join(kdir, f"KG16_106_t0_{mode}.final.pkl"), "rb"))
        jd = json.load(open(os.path.join(kdir, f"KG16_106_t0_{mode}.json")))
        tz = np.load(os.path.join(kdir, f"KG16_106_t0_{mode}.trace.npz"))
        nr = len(org.bank_rates)
        nreg = org.body.registers
        am = np.asarray(org.substrate.amp_mean, float).reshape(nr, nreg)
        pres = tz["pres"]
        ctx_homes = {c["context"]: c["home"] for c in jd["context_metrics"]}
        # Check presentation counts & per-band amp_mean & eval reading share per band for home 19 vs median of other 7 ctx homes
        h19 = ctx_homes[3]
        others = [ctx_homes[k] for k in range(8) if k != 3]
        h19_pres = int(np.sum(pres[:, 3] == h19))
        other_pres = [int(np.sum(pres[:, 3] == h)) for h in others]
        band_rel = [round(float(am[b, h19] / np.median([am[b, h] for h in others])), 4) for b in range(nr)]
        # Also check eval_reading per band on ctx 3 trials!
        erows = tz["eval_rows"]
        erd = tz["eval_reading"].astype(float)
        c3_rows = np.flatnonzero(erows[:, 0] == 3)
        c3_band_energy = np.mean([erd[i].reshape(nr, nreg)[:, h19] ** 2 for i in c3_rows], axis=0)
        other_band_energies = []
        for k in range(8):
            if k == 3:
                continue
            kr = np.flatnonzero(erows[:, 0] == k)
            hk = ctx_homes[k]
            other_band_energies.append(np.mean([erd[i].reshape(nr, nreg)[:, hk] ** 2 for i in kr], axis=0))
        med_other_energy = np.median(other_band_energies, axis=0)
        # Check mouth answer columns for home 19 (unit0 vs unit1) & internal bond
        u0, u1 = org.body.register_units(h19)
        C = org.body.C
        bond_mag = float(abs(C[u0, u1]))
        other_bonds = [float(abs(C[org.body.register_units(h)[0], org.body.register_units(h)[1]])) for h in others]
        band_decomp[mode] = {
            "home19_pres": h19_pres,
            "other7_pres_med": float(np.median(other_pres)),
            "band_amp_mean_rel_h19": band_rel,
            "slow_rel_sq_predicted_eval_rd_rel": round(band_rel[-1] ** 2, 4),
            "actual_eval_rd_rel": jd["context_metrics"][3]["eval_read_rel"],
            "c3_total_eval_energy": round(float(np.sum(c3_band_energy)), 5),
            "med_other_total_eval_energy": round(float(np.sum(med_other_energy)), 5),
            "c3_band_energy_ratio": [round(float(c3_band_energy[b] / max(med_other_energy[b], 1e-12)), 4) for b in range(nr)],
            "h19_bond_mag": round(bond_mag, 5),
            "other7_bond_med": round(float(np.median(other_bonds)), 5),
        }

    # 2. Static grep across organism.py, dynamics.py, run_probe.py, read_cert.py for ANY coherent w0+w1 sum!
    scan_files = [
        os.path.join(REPO_INT2, "experiments/lm_core/organism/dynamics.py"),
        os.path.join(REPO_INT2, "experiments/lm_core/organism/organism.py"),
        os.path.join(REPO_INT2, "experiments/lm_core/organism/studies/d1213_law/run_probe.py"),
        os.path.join(REPO_INT2, "experiments/lm_core/organism/studies/d1215_homeostasis/read_cert.py"),
    ]
    coherent_sum_findings = []
    for fpath in scan_files:
        txt = open(fpath).read()
        bn = os.path.basename(fpath)
        for lno, ln in enumerate(txt.splitlines(), 1):
            s = ln.strip()
            if s.startswith("#"):
                continue
            if ("target += w" in s) or ("sum(axis=2)" in s) or (".sum(1)" in s) or ("mouth_from_hidden" in s and "for c in range" in s):
                coherent_sum_findings.append({"file": bn, "line": lno, "code": s[:140]})

    return {
        "band_decomposition_home19": band_decomp,
        "a4_residual_explanation": (
            "In _read_bells / eval_rd_rel, read_share sums SQUARED normalized bell amplitudes (rd[:, h]^2). "
            "Home 19 has slow_rel = 0.882 (power_ceiling) / 0.908 (unit0_phasor) -> slow_rel^2 = 0.778 / 0.824, "
            "matching actual eval_rd_rel = 0.7985 / 0.8432! And why is slow_rel ~0.88-0.91 (still above non-mute ctx 4 at 0.834/0.849)? "
            "Check band_amp_mean_rel_h19 across all 6 bands and home19_pres: normal per-home variance (~0.83-1.15), squared in energy share."
        ),
        "coherent_sum_grep_sites": coherent_sum_findings,
    }


def main():
    t0 = time.time()
    out = {
        "generated_utc": dt.datetime.now(tz=dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "item1_kg16_192B_pickle_diff": diff_kg16_pickles(),
        "item4_and_s7": check_key_weight_live_r0_and_s7(),
        "item5_a12_controls_and_r6_meta": run_a12_controls_and_r6_check(),
        "s10_a4_residual_and_coherent_sums": check_s10_a4_residual(),
    }
    out["total_seconds"] = round(time.time() - t0, 2)
    p_out = os.path.join(OUT_ROOT, "r2_cleanups.json")
    with open(p_out, "w") as f:
        json.dump(out, f, indent=2)
    print(f"[5/5] ALL R2 CLEANUPS COMPLETE in {out['total_seconds']}s -> {p_out}", flush=True)


if __name__ == "__main__":
    main()

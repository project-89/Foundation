#!/usr/bin/env python3
"""
Part A Development Rescue & Gate Non-Regression Wrapper for the 1-line mute-home
bell readout fix in dynamics.py.

EPISTEMIC SCOPE:
  STRICTLY A DEVELOPMENT RESCUE & NON-REGRESSION TEST — NOT A FRESH-SEED CLAIM.
  All source repositories (/Users/parzival/workspace/foundation-lean-integrate2,
  /Users/parzival/workspace/foundation-organism, /Users/parzival/workspace/foundation-runs)
  are accessed strictly READ-ONLY. All outputs and Numba caches are written strictly
  inside /Users/parzival/workspace/foundation-scratch/mute_home_test/.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import inspect
import json
import math
import os
import pickle
import sys
import time
import types
from collections import Counter

# Enforce single-threaded execution per worker & isolated caches BEFORE importing numpy/numba
OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/mute_home_test"
os.makedirs(os.path.join(OUT_ROOT, "numba_cache"), exist_ok=True)
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["NUMBA_CACHE_DIR"] = os.path.join(OUT_ROOT, "numba_cache")
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["ORGANISM_SPARSE"] = "0"
os.environ["ORGANISM_NOISE_THREAD"] = "0"
os.environ.setdefault("HISTORY_VOCAB", "16")

import numpy as np  # noqa: E402
from numba import njit  # noqa: E402

EXP_ROOT = "/Users/parzival/workspace/foundation-lean-integrate2/experiments"
STUDIES_ROOT = os.path.join(EXP_ROOT, "lm_core", "organism", "studies")
RUNS_ROOT = "/Users/parzival/workspace/foundation-runs"

if EXP_ROOT not in sys.path:
    sys.path.insert(0, EXP_ROOT)

from lm_core.organism import dynamics, gate  # noqa: E402

# Save pristine references to original unmodified step loops immediately upon import
_ORIG_STEPS = dynamics._steps
_ORIG_STEPS_FAST = dynamics._steps_fast
_ORIG_STEP_LOOPS = dict(dynamics.STEP_LOOPS)
_ORIG_SRC = inspect.getsource(_ORIG_STEPS.py_func)
_ORIG_GLOBALS = dict(_ORIG_STEPS.py_func.__globals__)

_TARGET_LINE = "slot_target[m] = bank_scale * target / max(abs(target), 1e-300)   # the slot's phase, at the ceiling"
_COMPILED_MODES: dict[str, tuple] = {}

VALID_MODES = ("unmodified", "monopole", "power_ceiling", "unit0_phasor")


def _build_steps_for_mode(mode: str):
    """Build (exact_dispatcher, fast_dispatcher) for a bell slot_target mode without touching disk in source repo."""
    if mode == "unmodified":
        return _ORIG_STEPS, _ORIG_STEPS_FAST
    if mode in _COMPILED_MODES:
        return _COMPILED_MODES[mode]

    # Strip the @njit(...) decorator line(s) from the original function source
    lines = _ORIG_SRC.splitlines()
    def_idx = next(i for i, ln in enumerate(lines) if ln.startswith("def _steps("))
    body_src = "\n".join(lines[def_idx:])
    assert body_src.count(_TARGET_LINE) == 1, f"Expected exact target line once in _steps, got {body_src.count(_TARGET_LINE)}"

    indent = "                    "  # 20 spaces inside `for m in range(n_registers):`
    if mode == "monopole":
        patched_src = body_src
    elif mode == "power_ceiling":
        repl = "slot_target[m] = complex(bank_scale, 0.0)   # (b1) power_ceiling"
        patched_src = body_src.replace(_TARGET_LINE, repl, 1)
    elif mode == "unit0_phasor":
        repl = (
            "w0_bell = state[b, first_hidden + m * per_register]\n"
            f"{indent}slot_target[m] = bank_scale * w0_bell / max(abs(w0_bell), 1e-300)   # (c3) unit0_phasor"
        )
        patched_src = body_src.replace(_TARGET_LINE, repl, 1)
    else:
        raise ValueError(f"Unknown bell mode {mode!r}; choose from {VALID_MODES}")

    # Rename function uniquely per mode
    fn_name = f"_steps_{mode}"
    patched_src = patched_src.replace("def _steps(", f"def {fn_name}(", 1)

    ns = dict(_ORIG_GLOBALS)
    exec(compile(patched_src, f"<mute_home_patch:{mode}>", "exec"), ns)
    py_fn = ns[fn_name]

    exact_disp = njit(cache=False, nogil=True)(py_fn)
    fast_py = types.FunctionType(
        py_fn.__code__, py_fn.__globals__, fn_name + "_fast", py_fn.__defaults__, py_fn.__closure__
    )
    fast_py.__qualname__ = py_fn.__qualname__ + "_fast"
    fast_disp = njit(cache=False, nogil=True, fastmath=dynamics.FAST_MATH)(fast_py)
    _COMPILED_MODES[mode] = (exact_disp, fast_disp)
    return exact_disp, fast_disp


def install_bell_mode(mode: str) -> None:
    """Switch ONLY the bell slot_target law in lm_core.organism.dynamics in memory."""
    if mode not in VALID_MODES:
        raise ValueError(f"Unknown mode {mode!r}")
    exact_disp, fast_disp = _build_steps_for_mode(mode)
    dynamics._steps = exact_disp
    dynamics._steps_fast = fast_disp
    dynamics.STEP_LOOPS["exact"] = exact_disp
    dynamics.STEP_LOOPS["fast"] = fast_disp


def organism_digest(org) -> dict:
    """Exact K-C1 / replay.digest SHA-256 hashes of every mutable organism array and counter."""
    def h(x):
        return hashlib.sha256(np.ascontiguousarray(np.asarray(x)).tobytes()).hexdigest()

    sub, body, filing = org.substrate, org.body, org.filing
    out = {
        "C": h(body.C),
        "state": h(sub.state),
        "in_use": h(filing.in_use),
        "presentations": h(filing.presentations),
        "stats": hashlib.sha256(repr(sorted(filing.stats.items())).encode()).hexdigest(),
        "elapsed": repr(float(getattr(sub, "elapsed", 0.0))),
    }
    if getattr(sub, "bank_state", None) is not None:
        out["bank_state"] = h(sub.bank_state)
    if getattr(sub, "amp_mean", None) is not None:
        out["amp_mean"] = h(sub.amp_mean)
    if getattr(body, "key_weight", None) is not None:
        out["key_weight"] = h(body.key_weight)
    if getattr(body, "ctx_w", None) is not None:
        out["ctx_w"] = h(body.ctx_w)
    return out


def _import_vocab_run_probe():
    """Import d388_vocab + d1213_law run_probe in exact study order."""
    paths = [
        os.path.join(STUDIES_ROOT, "d1213_law"),
        os.path.join(STUDIES_ROOT, "d388_vocab"),
        os.path.join(STUDIES_ROOT, "d369_history"),
        os.path.join(STUDIES_ROOT, "d378_long"),
    ]
    for p in reversed(paths):
        if p not in sys.path:
            sys.path.insert(0, p)
    import history_world_vocab  # noqa: F401
    import history_world as hw
    import run_probe as rp
    return rp, hw


def load_fcxp0ksl_gate_config(one_turn: bool = False) -> dict:
    """Load exact standing FCXP0KSL Gate config from d1244/gate_l (11.263)."""
    ref_path = os.path.join(RUNS_ROOT, "d1244", "gate_l", "FCXP0KSL_R64_W64_life_101.json")
    cfg = dict(json.load(open(ref_path))["config"])
    if one_turn:
        cfg.update({"cycle": "exact", "pacemaker": 64, "one_turn": True})
    return cfg


def load_kg16_config() -> dict:
    """Load exact extra config from stored d1233/runs/KG16_106_t0.json."""
    ref_path = os.path.join(RUNS_ROOT, "d1233", "runs", "KG16_106_t0.json")
    return dict(json.load(open(ref_path))["extra"])


def run_sequence_life(
    mode: str,
    seed: int,
    K: int,
    depth: int,
    per_combo: int,
    extra_in: dict,
    eval_nulls: bool = False,
    out_prefix: str | None = None,
) -> dict:
    """Run an exact run_probe.py sequence life (training + normal eval, optionally shuffled/frozen nulls)."""
    install_bell_mode(mode)
    rp, hw = _import_vocab_run_probe()

    T = 2
    t0 = time.time()
    rec = {"pres": [], "train_tgt": [], "train_match": [], "train_roles": [], "train_reading": []}
    contexts, targets = list(range(K)), list(range(K, K + T))
    combos = [(c, t) for c in contexts for t in targets]
    n_train = len(combos) * per_combo

    world, fillers = hw.make_history_world(seed, K, depth, T, width=64)
    extra = dict(extra_in)
    noise_tag = int(extra.pop("noise_tag", 0))
    org = gate.make_organism(dict(hw.CORE, **extra), world, seed, noise_tag)
    rp.attach_hooks(org, world, depth, n_train, rec)

    rng = np.random.default_rng([seed, 326])
    order = [combo for combo in combos for _ in range(per_combo)]
    rng.shuffle(order)
    wins = {"context": 0, "target": 0}
    filler_wins = 0
    curve, split_trials = [], []

    for i, (c, t) in enumerate(order):
        org.oracle_class = None
        noisy, mask = world.present(c, rng, 1)
        wins["context"] += int(org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))[1])
        for f in fillers:
            noisy, mask = world.present(f, rng, 1)
            filler_wins += int(org.learn_from_reward(noisy[0], mask[0], lambda a, f=f: world.reward(f, a))[1])
        org.oracle_class = c % 4
        noisy, mask = world.present(t, rng, 1)
        splits_before = org.filing.stats.get("context_splits", 0)
        ok = int(org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))[1])
        wins["target"] += ok
        curve.append(ok)
        if org.filing.stats.get("context_splits", 0) > splits_before:
            split_trials.append(i)
        if (i + 1) % 128 == 0:
            print(f"[{mode}] train {i + 1}/{n_train} ({time.time() - t0:.1f}s) tgt_win={wins['target']/(i+1):.3f}", flush=True)

    train_seconds = time.time() - t0
    training = {k: v / len(order) for k, v in wins.items()}
    if fillers:
        training["filler"] = filler_wins / (len(order) * len(fillers))
    stats_after_training = dict(org.filing.stats)

    # Save pristine post-training organism (hooks off) BEFORE evaluation
    trained_org = rp.fresh_copy(org)
    dig = organism_digest(trained_org)

    if out_prefix:
        os.makedirs(os.path.dirname(out_prefix), exist_ok=True)
        with open(out_prefix + ".final.pkl", "wb") as f:
            pickle.dump(trained_org, f, protocol=pickle.HIGHEST_PROTOCOL)

    # Strip hooks from org before eval (exact run_probe behavior)
    for k in rp.HOOKS:
        org.__dict__.pop(k, None)

    t_eval = time.time()
    codes = np.asarray(world.cue_codes)
    tr = {"match": [], "reading": [], "rows": []}
    if eval_nulls:
        normal, shuffled, frozen, registers = rp.evaluate_copy(
            org, world, fillers, seed, combos, contexts, targets, codes, tr
        )
    else:
        # Normal pass ONLY — exact streams & calls as run_probe.evaluate_copy's normal pass
        erng = np.random.default_rng([seed, 1326])
        pairs = [combo for combo in combos for _ in range(hw.EVAL_PER_COMBO)]
        erng.shuffle(pairs)
        presentations = [
            (world.present(c, erng, 1), [world.present(f, erng, 1) for f in fillers], world.present(t, erng, 1))
            for c, t in pairs
        ]
        R = org.body.registers
        right = {"context": [], "target": [], "by_combo": {f"{c}_{t}": [] for c, t in combos}}
        filler_right = []
        reg_sets = {cue: set() for cue in contexts + targets + fillers}
        for i, ((c, t), ((cn, cm), fp, (tn, tm))) in enumerate(zip(pairs, presentations)):
            org.oracle_class = None
            r = org.respond(cn[0], cm[0], learn=False, rng=np.random.default_rng([seed, 2326, i, 0]))
            right["context"].append(world.reward(c, r.action))
            reg_sets[c].add(int(r.register))
            ctx_home = int(r.register)
            for j, (f, (fn, fm)) in enumerate(zip(fillers, fp)):
                r = org.respond(fn[0], fm[0], learn=False, rng=np.random.default_rng([seed, 2326, i, 2 + j]))
                filler_right.append(world.reward(f, r.action))
                reg_sets[f].add(int(r.register))
            org.oracle_class = c % 4
            reading = rp.onset_reading(org)
            r = org.respond(tn[0], tm[0], learn=False, rng=np.random.default_rng([seed, 2326, i, 1]))
            ok = world.reward_after(c, t, r.action)
            right["target"].append(ok)
            right["by_combo"][f"{c}_{t}"].append(ok)
            reg_sets[t].add(int(r.register))
            tr["match"].append(np.asarray(getattr(org, "_gain_match", np.zeros(R)), np.float32))
            tr["reading"].append(reading if reading is not None else np.zeros(0, np.float32))
            tr["rows"].append((c, t, ctx_home, int(r.register), int(r.action), int(ok)))
        normal = {
            "context": float(np.mean(right["context"])),
            "target": float(np.mean(right["target"])),
            "by_combo": {k: float(np.mean(v)) for k, v in right["by_combo"].items()},
        }
        if fillers:
            normal["filler"] = float(np.mean(filler_right))
        registers = {str(k): sorted(v) for k, v in reg_sets.items()}
        shuffled, frozen = None, None
    eval_seconds = time.time() - t_eval

    # Compute exact census metrics on trained_org + traces
    pres_arr = np.array(rec["pres"], np.int32)
    tt_arr = np.array(
        [[r["trial"], r["ctx"], r["tgt"], r["home"], r["rewarded"]] for r in rec["train_tgt"]], np.int32
    )

    def stack(rows):
        if not rows:
            return np.zeros((0, 0), np.float32)
        n = max(len(r) for r in rows)
        out_ = np.full((len(rows), n), np.nan, np.float32)
        for k_i, r_i in enumerate(rows):
            out_[k_i, :len(r_i)] = r_i
        return out_

    rd_arr = stack(rec["train_reading"]).astype(float)
    ck_rd_arr = stack(tr["reading"]).astype(float)
    ck_rows_arr = np.array(tr["rows"], np.int32)

    ctx_metrics = compute_context_metrics(trained_org, pres_arr, tt_arr, rd_arr, ck_rd_arr, ck_rows_arr, normal, K)

    res = {
        "mode": mode,
        "seed": seed,
        "K": K,
        "T": T,
        "depth": depth,
        "per_combo": per_combo,
        "noise_tag": noise_tag,
        "extra": extra,
        "training": training,
        "eval": normal,
        "shuffled": shuffled,
        "frozen": frozen,
        "registers": registers,
        "in_use": int(trained_org.filing.in_use.sum()),
        "stats": stats_after_training,
        "train_curve": curve,
        "split_trials": split_trials,
        "digest": dig,
        "context_metrics": ctx_metrics,
        "train_seconds": round(train_seconds, 2),
        "eval_seconds": round(eval_seconds, 2),
        "total_seconds": round(time.time() - t0, 2),
        "fillers": fillers,
    }

    if out_prefix:
        with open(out_prefix + ".json", "w") as f:
            json.dump(res, f, indent=2)
        np.savez_compressed(
            out_prefix + ".trace.npz",
            pres=pres_arr,
            train_tgt=tt_arr,
            train_match=stack(rec["train_match"]),
            train_roles=np.array(rec["train_roles"], np.int8),
            train_reading=stack(rec["train_reading"]),
            eval_match=stack(tr["match"]),
            eval_reading=stack(tr["reading"]),
            eval_rows=ck_rows_arr,
        )
    return res


def compute_context_metrics(org, pres, tt, rd, ck_rd, ck_rows, eval_normal, K: int) -> list[dict]:
    """Exact census.py context home metrics (|delta-pi|, slow_rel, read_rel, eval_read_rel, ctx_eval)."""
    body = org.body
    sub = org.substrate
    C = np.asarray(body.C)
    width = int(body.width)
    nreg = int(body.registers)
    nr = len(org.bank_rates) if getattr(org, "bank_rates", None) is not None else 0
    amp_mean = (
        np.asarray(sub.amp_mean, float).reshape(nr, nreg)
        if (nr > 0 and getattr(sub, "amp_mean", None) is not None)
        else None
    )
    ctx_pres = pres[pres[:, 1] == 0]
    ctx_cues = ctx_pres[:, 2]
    by_combo = eval_normal.get("by_combo", {})

    raw = []
    for k in range(K):
        mask_k = ctx_cues == k
        h = int(Counter(ctx_pres[mask_k, 3].tolist()).most_common(1)[0][0])
        u = np.asarray(body.register_units(h))
        k0, k1 = C[u[0], :width], C[u[1], :width]
        c = np.vdot(k0, k1) / max(float(np.linalg.norm(k0)) * float(np.linalg.norm(k1)), 1e-300)
        coh = float(abs(c))
        delta = float(np.angle(c))
        near_pi = float(abs(abs(delta) - math.pi))
        slow_mean = float(amp_mean[nr - 1, h]) if amp_mean is not None else float("nan")

        # Training onset reading share (exact census.py / units_scan_358.py formula)
        read_share = float("nan")
        if tt.size > 0 and rd.size > 0:
            rows_k = np.flatnonzero(tt[:, 1] == k)
            if len(rows_k) > 0:
                read_share = float(np.mean([(rd[i].reshape(nr, -1)[:, h] ** 2).sum() for i in rows_k]))

        # Eval onset reading share (col 0 of ck_rows is ctx!)
        eval_read_share = float("nan")
        if ck_rows.size > 0 and ck_rd.size > 0:
            erows_k = np.flatnonzero(ck_rows[:, 0] == k)
            if len(erows_k) > 0:
                eval_read_share = float(np.mean([(ck_rd[i].reshape(nr, -1)[:, h] ** 2).sum() for i in erows_k]))

        combo_vals = [float(v) for ck_name, v in by_combo.items() if ck_name.startswith(f"{k}_")]
        ctx_eval = float(np.mean(combo_vals)) if combo_vals else float("nan")
        raw.append((k, h, coh, delta, near_pi, slow_mean, read_share, eval_read_share, ctx_eval))

    out = []
    for idx, (k, h, coh, delta, near_pi, slow_mean, read_share, eval_read_share, ctx_eval) in enumerate(raw):
        other_slow = [x[5] for j, x in enumerate(raw) if j != idx and np.isfinite(x[5])]
        other_rd = [x[6] for j, x in enumerate(raw) if j != idx and np.isfinite(x[6])]
        other_erd = [x[7] for j, x in enumerate(raw) if j != idx and np.isfinite(x[7])]
        med_slow = float(np.median(other_slow)) if other_slow else float("nan")
        med_rd = float(np.median(other_rd)) if other_rd else float("nan")
        med_erd = float(np.median(other_erd)) if other_erd else float("nan")
        out.append({
            "context": k,
            "home": h,
            "coh": round(coh, 6),
            "delta": round(delta, 6),
            "near_pi": round(near_pi, 6),
            "slow_mean": round(slow_mean, 6),
            "slow_rel": round(slow_mean / med_slow, 4) if (med_slow and med_slow > 0) else float("nan"),
            "read_share": round(read_share, 6) if np.isfinite(read_share) else None,
            "read_rel": round(read_share / med_rd, 4) if (med_rd and med_rd > 0 and np.isfinite(read_share)) else None,
            "eval_read_share": round(eval_read_share, 6) if np.isfinite(eval_read_share) else None,
            "eval_read_rel": round(eval_read_share / med_erd, 4) if (med_erd and med_erd > 0 and np.isfinite(eval_read_share)) else None,
            "ctx_eval": round(ctx_eval, 6),
        })
    return out


def cmd_bit_identity(args):
    """Mandatory bit-identity check: unmodified vs monopole wrapper (and verify b1/c3 do diverge on bells)."""
    extra = load_kg16_config()
    out_dir = os.path.join(OUT_ROOT, "bit_identity")
    os.makedirs(out_dir, exist_ok=True)
    print("=== BIT-IDENTITY CHECK (seed=105, K=8, depth=4, per_combo=6, write_keys='none') ===", flush=True)
    results = {}
    for mode in ("unmodified", "monopole", "power_ceiling", "unit0_phasor"):
        res = run_sequence_life(
            mode=mode, seed=105, K=8, depth=4, per_combo=6, extra_in=extra, eval_nulls=False,
            out_prefix=os.path.join(out_dir, f"smoke_{mode}")
        )
        results[mode] = res
        print(
            f"  mode={mode:14s} time={res['total_seconds']:5.1f}s (train {res['train_seconds']:.1f}s, eval {res['eval_seconds']:.1f}s) "
            f"eval={res['eval']['target']:.4f} in_use={res['in_use']}",
            flush=True,
        )

    u, m = results["unmodified"], results["monopole"]
    dig_diffs = {k: (u["digest"].get(k), m["digest"].get(k)) for k in set(u["digest"]) | set(m["digest"]) if u["digest"].get(k) != m["digest"].get(k)}
    curve_same = u["train_curve"] == m["train_curve"]
    eval_same = u["eval"] == m["eval"]
    # Also compare trace npz byte/array equality
    tu = np.load(os.path.join(out_dir, "smoke_unmodified.trace.npz"))
    tm = np.load(os.path.join(out_dir, "smoke_monopole.trace.npz"))
    trace_diffs = [k for k in tu.files if not np.array_equal(tu[k], tm[k], equal_nan=True)]
    bit_identical = (not dig_diffs) and curve_same and eval_same and (not trace_diffs)

    # Check that power_ceiling and unit0_phasor actually alter bank_state (liveness check)
    pc_diff_keys = sorted(k for k in u["digest"] if u["digest"][k] != results["power_ceiling"]["digest"][k])
    u0_diff_keys = sorted(k for k in u["digest"] if u["digest"][k] != results["unit0_phasor"]["digest"][k])

    summary = {
        "bit_identical_unmodified_vs_monopole": bit_identical,
        "digest_diffs": dig_diffs,
        "curve_same": curve_same,
        "eval_same": eval_same,
        "trace_diffs": trace_diffs,
        "power_ceiling_diff_keys": pc_diff_keys,
        "unit0_phasor_diff_keys": u0_diff_keys,
        "timings": {k: {"train_s": v["train_seconds"], "eval_s": v["eval_seconds"], "total_s": v["total_seconds"]} for k, v in results.items()},
    }
    with open(os.path.join(out_dir, "bit_identity_summary.json"), "w") as f:
        json.dump(summary, f, indent=2)
    print(f"BIT-IDENTITY unmodified vs monopole: {'PASS (EXACT BIT-FOR-BIT)' if bit_identical else 'FAIL'}", flush=True)
    print(f"  power_ceiling differs from baseline on: {pc_diff_keys}", flush=True)
    print(f"  unit0_phasor  differs from baseline on: {u0_diff_keys}", flush=True)
    if not bit_identical:
        sys.exit(2)


def cmd_time_kg16(args):
    """Time 1 per_combo (=16 sequences) of KG16_106_t0 to estimate exact full-run duration."""
    extra = load_kg16_config()
    t0 = time.time()
    res = run_sequence_life(mode="monopole", seed=106, K=8, depth=16, per_combo=args.per_combo, extra_in=extra, eval_nulls=False)
    print(
        f"KG16_106_t0 timing probe (per_combo={args.per_combo}, {16*args.per_combo} seq): "
        f"train={res['train_seconds']:.1f}s ({res['train_seconds']/(16*args.per_combo):.3f}s/seq), "
        f"eval_normal={res['eval_seconds']:.1f}s, "
        f"projected full 48/combo train={res['train_seconds']*48/args.per_combo:.0f}s + eval={res['eval_seconds']:.0f}s",
        flush=True,
    )


def cmd_gate_job(args):
    """Run one Gate part (life or controls) for one seed & bell mode."""
    install_bell_mode(args.mode)
    cfg = load_fcxp0ksl_gate_config(one_turn=args.one_turn)
    tag = "gate_ot" if args.one_turn else "gate"
    out_dir = os.path.join(OUT_ROOT, tag, args.mode)
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, f"{args.part}_{args.seed}.json")
    t0 = time.time()
    rec = gate.run_part(args.part, args.seed, cfg, per_cue=gate.PER_CUE, eval_reps=gate.EVAL_REPS)
    elapsed = round(time.time() - t0, 2)
    rec["mode"] = args.mode
    rec["part"] = args.part
    rec["seed"] = args.seed
    rec["seconds"] = elapsed
    rec["config"] = cfg
    with open(out_path, "w") as f:
        json.dump(rec, f, indent=2)
    print(f"[gate/{args.mode}] {args.part} seed={args.seed} done in {elapsed:.1f}s -> {out_path}", flush=True)


def cmd_score_gate(args):
    """Score R1-R5 across all modes and seeds, and check monopole bit-identity vs stored d1244/gate_l."""
    tag = "gate_ot" if args.one_turn else "gate"
    seeds = [int(s) for s in args.seeds.split(",")]
    modes = args.modes.split(",")
    summary = {}
    for mode in modes:
        out_dir = os.path.join(OUT_ROOT, tag, mode)
        R = {}
        for s in seeds:
            for part in ("life", "controls"):
                p = os.path.join(out_dir, f"{part}_{s}.json")
                if os.path.exists(p):
                    R[(part, s)] = json.load(open(p))
        print(f"\n=== GATE [{tag}] mode={mode} seeds={seeds} ===", flush=True)
        rows = gate.score(R, seeds)
        per_seed = {str(s): gate.seed_rungs(R, s) for s in seeds}
        r15_pass = sum(int(bool(per_seed[str(s)].get(r))) for s in seeds for r in ("R1", "R2", "R3", "R4", "R5"))
        r15_total = 5 * len(seeds)
        # Check exact match of monopole against stored d1244/gate_l if standard gate
        stored_match = None
        if mode == "monopole" and not args.one_turn:
            matches = {}
            for s in seeds:
                for part in ("life", "controls"):
                    ref_p = os.path.join(RUNS_ROOT, "d1244", "gate_l", f"FCXP0KSL_R64_W64_{part}_{s}.json")
                    if os.path.exists(ref_p) and (part, s) in R:
                        ref = json.load(open(ref_p))
                        cur = R[(part, s)]
                        ignore = {"seconds", "name", "mode", "cues", "per_cue", "eval_reps", "config"}
                        diffs = [k for k in set(ref) | set(cur) if k not in ignore and ref.get(k) != cur.get(k)]
                        matches[f"{part}_{s}"] = (len(diffs) == 0, diffs)
            stored_match = matches
            print(f"  monopole vs stored d1244/gate_l exact field match: {all(v[0] for v in matches.values())} ({matches})", flush=True)
        summary[mode] = {
            "r15_pass": r15_pass,
            "r15_total": r15_total,
            "per_seed": per_seed,
            "stored_d1244_match": stored_match,
            "life_metrics": {
                str(s): {
                    "A_after_A": R[("life", s)]["A_after_A"],
                    "A_after_restart": R[("life", s)]["A_after_restart"],
                    "B_after_B": R[("life", s)]["B_after_B"],
                    "A_after_B": R[("life", s)]["A_after_B"],
                    "rev_new": R[("life", s)]["revision"]["new_rule"],
                    "rev_others_abs": R[("life", s)]["revision"]["others_mean_abs_change"],
                    "rev_new_restart": R[("life", s)]["revision"]["new_rule_after_restart"],
                    "seconds": R[("life", s)]["seconds"],
                }
                for s in seeds
                if ("life", s) in R
            },
            "control_metrics": {
                str(s): {
                    "frozen_A": R[("controls", s)]["frozen_A"],
                    "shuffled_A": R[("controls", s)]["shuffled_A"],
                    "shuffled_B": R[("controls", s)]["shuffled_B"],
                    "seconds": R[("controls", s)]["seconds"],
                }
                for s in seeds
                if ("controls", s) in R
            },
        }
    out_summary = os.path.join(OUT_ROOT, tag, "gate_summary.json")
    with open(out_summary, "w") as f:
        json.dump(summary, f, indent=2)
    print(f"\nSaved Gate summary to {out_summary}", flush=True)


def cmd_replay_kg16(args):
    """Exact closed-loop replay of KG16_106_t0 under a specified bell mode."""
    extra = load_kg16_config()
    out_dir = os.path.join(OUT_ROOT, "kg16_106_t0")
    os.makedirs(out_dir, exist_ok=True)
    out_prefix = os.path.join(out_dir, f"KG16_106_t0_{args.mode}")
    print(f"=== REPLAY KG16_106_t0 mode={args.mode} (seed=106, K=8, depth=16, per_combo={args.per_combo}) ===", flush=True)
    res = run_sequence_life(
        mode=args.mode,
        seed=106,
        K=8,
        depth=16,
        per_combo=args.per_combo,
        extra_in=extra,
        eval_nulls=args.eval_nulls,
        out_prefix=out_prefix,
    )
    print(f"DONE KG16_106_t0 [{args.mode}] in {res['total_seconds']:.1f}s (train {res['train_seconds']:.1f}s, eval {res['eval_seconds']:.1f}s)", flush=True)
    print(f"  overall eval_target = {res['eval']['target']:.6f}", flush=True)
    for c in res["context_metrics"]:
        mark = " <--- MUTE BASELINE" if c["context"] == 3 else ""
        print(
            f"  ctx={c['context']} home={c['home']:3d} |d-pi|={c['near_pi']:.4f} "
            f"slow_rel={c['slow_rel']:.3f} read_rel={c['read_rel']} eval_rd_rel={c['eval_read_rel']} "
            f"eval={c['ctx_eval']:.4f}{mark}",
            flush=True,
        )


def main():
    p = argparse.ArgumentParser(description="Part A dev rescue & Gate non-regression harness")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("bit_identity", help="Verify unmodified vs monopole bit-identity + liveness of b1/c3")

    pt = sub.add_parser("time_kg16", help="Short timing probe of KG16_106_t0")
    pt.add_argument("--per-combo", type=int, default=2)

    pg = sub.add_parser("gate_job", help="Run one Gate part (life/controls) for one seed & mode")
    pg.add_argument("--mode", required=True, choices=VALID_MODES)
    pg.add_argument("--part", required=True, choices=("life", "controls"))
    pg.add_argument("--seed", type=int, required=True)
    pg.add_argument("--one-turn", action="store_true")

    ps = sub.add_parser("score_gate", help="Score Gate R1-R5 across modes")
    ps.add_argument("--modes", default="monopole,power_ceiling,unit0_phasor")
    ps.add_argument("--seeds", default="101,102,103,104")
    ps.add_argument("--one-turn", action="store_true")

    pk = sub.add_parser("replay_kg16", help="Replay KG16_106_t0 closed-loop")
    pk.add_argument("--mode", required=True, choices=VALID_MODES)
    pk.add_argument("--per-combo", type=int, default=48)
    pk.add_argument("--eval-nulls", action="store_true")

    args = p.parse_args()
    if args.cmd == "bit_identity":
        cmd_bit_identity(args)
    elif args.cmd == "time_kg16":
        cmd_time_kg16(args)
    elif args.cmd == "gate_job":
        cmd_gate_job(args)
    elif args.cmd == "score_gate":
        cmd_score_gate(args)
    elif args.cmd == "replay_kg16":
        cmd_replay_kg16(args)


if __name__ == "__main__":
    main()

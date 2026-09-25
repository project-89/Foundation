#!/usr/bin/env python3
"""Stage-1 runner for the negentropy loop (negloop). Integration only: it makes no science claims.

For ONE task (T1 | T2 | T3) and ONE world seed (--task-seed) it runs every requested arm through
the same protocol:

  (a) SYMMETRIC HYPERPARAMETER SELECTION. With one fixed selection seed (--selection-seed), draw
      the SAME number k of distinct candidates from each arm's hp_space() (uniformly, without
      replacement; arms whose hp_space has fewer than k entries use all of them, which is
      recorded). Arms that share a grid (A1_onebody, A1_replica, B_precise, C_gaussian_twin,
      G_heat_matched, I_shuffled all use the same 72-entry grid) therefore draw IDENTICAL
      candidates. Each candidate is trained on the full train stream with one fixed learner
      seed (SELECT_LEARNER_SEED, common to all candidates and arms) and scored by val
      predictive_info_bits. The winner is the arg-max; failed or non-finite candidates score
      -inf and are recorded.
        T1: val (task['val']).
        T2: the MEAN of val bits at the four eval points (A_after_A, A_after_B, B_after_B,
            Aprime_after_Aprime), each against its own world's prior. This rewards learning AND
            retention; selecting on A' alone would select for plasticity only.
        T3: val (in-distribution: drawn from the TRAIN combos; held-out combos are never seen
            during selection).
  TIED ARMS (default; --untie disables). G_heat_matched and I_shuffled are controls OF the
      treatment, so they run A1_replica's selected hyperparameters instead of their own
      selection:
        * G's defining property is that its dissipation matches the treatment run. Its internal
          shadow A1_replica uses G's cfg and seed, so with A1_replica's selected cfg and the same
          learner seed the shadow reproduces the reported A1_replica run exactly; an
          independently selected G would be heat-matched to a DIFFERENT A1 (its own cfg).
        * I_shuffled asks "same learner, joint structure destroyed".
      This means these two arms get no selection budget of their own. It is recorded in the
      JSON ('selection.mode' = 'tied:A1_replica'). With --untie they are selected like
      every other arm. --tie ARM[,ARM] ties further arms (e.g. B_precise, which is ~2/3 of all
      compute) the same way; that is NOT the default because it removes that arm's own
      selection budget.
  (b) FINAL RUNS. The selected config is retrained on the train stream with --seeds fresh
      learner seeds (0 .. n-1, disjoint from SELECT_LEARNER_SEED) and evaluated on TEST
      (T2: at every eval point on that world's test set; the contract test is Aprime). The
      same predict rng seed is used for every arm at a given learner seed (paired across
      arms). Every final run also scores the arm's UNTRAINED state (predict before any
      observe) on the same test set with the same rng.
  (c) INTERVENTION NULLS on the trained A1_replica couplings of every final seed:
      spectrum_null_params and timeconstant_null_params (negloop.interventions), --null-draws
      draws each, scored on the same test set with the SAME predict rng as the trained model
      (paired difference trained - null reported with its SE over items).
  (d) JSON (and a sidecar .npz with per-item test bits for later paired analysis).

EFFICIENCY (definition; see also JSON 'definitions'):
    I_nats      = ln 2 * info_bits_test        predictive information about the TEST targets,
                                               nats per target coordinate, relative to the
                                               train-stream empirical marginal prior (the
                                               same prior every arm is scored against)
    dS_per_samp = dS_med / n_stream            medium entropy (Q_bath / T, k_B = 1) exported by
                                               the arm's WHOLE apparatus (all chains) during
                                               observe() over the train stream, per stream
                                               sample offered (n_stream = len(train_stream),
                                               the same normaliser for every arm, including
                                               I_shuffled whose first S samples only fill its
                                               buffer)
    efficiency  = I_nats / dS_per_samp          [nats per target coord] / [k_B per train sample]
                = n_stream * I_nats / dS_med
  Companions: efficiency_gain uses (info_bits_test - info_bits_test_untrained) * ln 2 (the
  information the learning run added over the arm's own initial state); efficiency_per_chain
  divides dS_med additionally by n_chains (heat scales with the number of chains, so bits per
  k_B favour few chains). Efficiency is null for arms without a ledger (D, F) and when
  dS_per_samp <= 0.
  THIS IS NOT the Goldt-Seifert eta = (information stored in the parameters) / (total entropy
  production): the numerator is an intensive predictive score per query coordinate, the
  denominator uses the medium entropy only (Delta S_sys is not measured), so the draft's
  instrument gate "eta <= 1" does not apply to this number.

Usage (from any cwd; paths are absolute inside):
    python3 run_stage1.py --task T1 --quick                      # smoke: stream 300, k 2, 1 seed
    python3 run_stage1.py --task T2 --k 6 --seeds 3 --stream-len 3000 --workers 8
    python3 run_stage1.py --task T1,T2,T3 --k 6 --seeds 3        # one pool, one JSON per task
    python3 run_stage1.py --task T1 --arms A1_replica,D_backprop --k 2
Outputs (per task): <out-dir>/stage1_<task>_ts<seed>_n<stream>_k<k>_s<seeds>[_quick]_<stamp>.json
and a sidecar *_items.npz of per-item test bits (key '<arm>/seed<s>/<set>').

Parallelism: a process pool (spawn) with at most 8 workers; every job is one (arm, candidate)
training run or one (arm, seed) final run. Jobs are dispatched longest-expected-first, with
dependencies (an arm's finals wait for its selection; tied arms wait for A1_replica's).
BLAS threads are pinned to 1 per worker.
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import multiprocessing as mp  # noqa: E402
import platform  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
import traceback  # noqa: E402
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait  # noqa: E402

import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from negloop.api import check_predict_output  # noqa: E402
from negloop.learners import ARMS  # noqa: E402
from negloop.metrics import (circular_error, info_summary, paired_info_diff,  # noqa: E402
                             predictive_info_items)
from negloop.world import make_task  # noqa: E402

ALL_ARMS = ["A1_onebody", "A1_replica", "B_precise", "C_gaussian_twin", "D_backprop",
            "E_reservoir_pos", "E_reservoir_signed", "F_kv", "G_heat_matched", "H_native_clr",
            "I_frozen", "I_shuffled"]
TIED_DEFAULT = {"G_heat_matched": "A1_replica", "I_shuffled": "A1_replica"}
SELECT_LEARNER_SEED = 1000
DEFAULT_SELECTION_SEED = 20260922
MAX_WORKERS = 8
LN2 = math.log(2.0)

# Per-sample train cost and per-item predict cost (seconds, n_hid 12, wall under load average
# ~25-50; scripts/estimate_stage1_wall.py -> results/stage1/bench_costs.json). Used ONLY to order
# the job queue (longest first); measured costs of every job are in the output JSON.
COST_PER_SAMPLE = {"B_precise": 0.286, "G_heat_matched": 0.027, "E_reservoir_pos": 0.019,
                   "E_reservoir_signed": 0.018, "I_frozen": 0.010, "A1_replica": 0.009,
                   "A1_onebody": 0.0065, "I_shuffled": 0.0052, "H_native_clr": 0.005,
                   "C_gaussian_twin": 0.0038, "F_kv": 0.00125, "D_backprop": 0.00023}
COST_PER_ITEM = {"B_precise": 0.0115, "G_heat_matched": 0.0155, "E_reservoir_pos": 0.0033,
                 "E_reservoir_signed": 0.0037, "I_frozen": 0.020, "A1_replica": 0.021,
                 "A1_onebody": 0.0093, "I_shuffled": 0.016, "H_native_clr": 0.0136,
                 "C_gaussian_twin": 0.0093, "F_kv": 1e-5, "D_backprop": 1e-5}


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------


def sanitize(o):
    """JSON-safe copy: numpy scalars/arrays to Python, NaN/inf to None."""
    if isinstance(o, dict):
        return {str(k): sanitize(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [sanitize(v) for v in o]
    if isinstance(o, np.ndarray):
        return sanitize(o.tolist())
    if isinstance(o, (np.bool_,)):
        return bool(o)
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.floating, float)):
        f = float(o)
        return f if math.isfinite(f) else None
    if isinstance(o, (np.complexfloating, complex)):
        return {"re": sanitize(o.real), "im": sanitize(o.imag)}
    return o


_TASK_CACHE: dict = {}


def get_task(spec: dict) -> dict:
    key = json.dumps(spec, sort_keys=True)
    if key not in _TASK_CACHE:
        _TASK_CACHE[key] = make_task(spec["name"], spec["cfg"], spec["seed"])
    return _TASK_CACHE[key]


def arm_cfg(arm: str, hp: dict, task: dict, extra: dict | None = None) -> dict:
    """Candidate cfg plus the runner contract: D, E, F get the task's fixed target coords."""
    cls = ARMS[arm]
    cfg = json.loads(json.dumps(hp))
    if "target_idx" in cls.defaults:
        cfg["target_idx"] = [int(v) for v in task["target_idx"]]
    if extra:
        cfg.update(extra)
    return cfg


def rng_val(task_seed: int):
    return np.random.default_rng(np.random.SeedSequence([int(task_seed), 5, 0]))


def rng_test(task_seed: int, learner_seed: int, which: int = 0):
    return np.random.default_rng(np.random.SeedSequence([int(task_seed), 6, int(learner_seed),
                                                         int(which)]))


def evaluate(learner, eset, prior, n_bins, rng, params=None):
    """Predict on an eval set (cue, mask, targets); returns (summary dict, per-item bits, secs)."""
    cue, mask, tg = eset
    t0 = time.perf_counter()
    if params is None:
        probs = learner.predict(cue, mask, n_bins, rng)
    else:
        probs = learner.predict_with_params(params, cue, mask, n_bins, rng)
    secs = time.perf_counter() - t0
    check_predict_output(probs, len(cue), int((~np.asarray(mask)).sum()), n_bins)
    s = info_summary(probs, tg, prior)
    s["circ_err"] = circular_error(probs, tg)
    items = predictive_info_items(probs, tg, prior).mean(1)
    return s, items, probs, secs


def learner_extras(lrn) -> dict:
    out = {"n_params": int(lrn.n_params()), "memory_bytes": int(lrn.memory_bytes())}
    for attr in ("state_bytes", "optimizer_state_bytes", "n_fixed_params"):
        f = getattr(lrn, attr, None)
        if callable(f):
            try:
                out[attr] = int(f())
            except Exception:  # pragma: no cover - diagnostics only
                pass
    return out


def thermo_totals(th: dict | None) -> dict | None:
    if th is None:
        return None
    keys = ("Q_bath", "W_param", "W_clamp", "dU_total", "dS_med", "closure_residual",
            "closure_rel", "n_chains", "T", "dt", "steps", "chain_steps", "Q_by_tag",
            "closure_chain_mean_abs", "closure_chain_max_abs", "Q_ratio_to_ref", "Q_ref",
            "n_samples_observed", "n_samples_learned", "n_pd_projections")
    return {k: th[k] for k in keys if k in th}


def efficiency(bits: float, bits_untrained: float | None, th: dict | None, n_stream: int) -> dict:
    out = {"I_nats_per_coord": bits * LN2 if bits is not None else None,
           "dS_med_per_sample": None, "dS_med_per_chain_sample": None,
           "efficiency": None, "efficiency_gain": None, "efficiency_per_chain": None}
    if th is None or bits is None:
        return out
    dS = th.get("dS_med")
    nch = th.get("n_chains") or 1
    if dS is None or not math.isfinite(dS):
        return out
    per = dS / n_stream
    out["dS_med_per_sample"] = per
    out["dS_med_per_chain_sample"] = per / nch
    if per > 0:
        out["efficiency"] = bits * LN2 / per
        out["efficiency_per_chain"] = bits * LN2 / (per / nch)
        if bits_untrained is not None:
            out["efficiency_gain"] = (bits - bits_untrained) * LN2 / per
    return out


# ---------------------------------------------------------------------------
# worker
# ---------------------------------------------------------------------------


def run_job(job: dict) -> dict:
    """One training run (selection candidate or final seed). Never raises: errors are returned."""
    t_start = time.perf_counter()
    c_start = time.process_time()
    out = {"kind": job["kind"], "arm": job["arm"], "cand_idx": job.get("cand_idx"),
           "seed": job["learner_seed"], "hp": job["hp"], "error": None, "pid": os.getpid()}
    try:
        task = get_task(job["task_spec"])
        name = task["name"]
        n_bins = int(task["n_bins"])
        n_vis = int(task["n_vis"])
        arm = job["arm"]
        cfg = arm_cfg(arm, job["hp"], task, job.get("extra_cfg"))
        stream = task["train_stream"]
        n_stream = len(stream)
        predict_s = 0.0
        train_s = 0.0

        lrn = ARMS[arm](n_vis, cfg, int(job["learner_seed"]))
        out["cfg_full"] = sanitize({k: v for k, v in lrn.cfg.items() if k != "heat_ref"})
        out.update(learner_extras(lrn))

        final = job["kind"] == "final"
        ts = job["task_spec"]["seed"]
        ls = int(job["learner_seed"])
        untrained = None
        test_probs = None
        if final and job.get("untrained", True):
            eset = task["test"]
            s0, it0, _, sec = evaluate(lrn, eset, task["prior"], n_bins, rng_test(ts, ls))
            predict_s += sec
            untrained = {"bits": s0["bits"], "se": s0["se"], "circ_err": s0["circ_err"]}
            out["untrained_test"] = untrained

        # --- train, evaluating at the task's eval points --------------------------------
        if name == "T2":
            points = task["eval_points"]
            sets = task["test_sets"] if final else task["val_sets"]
            ev = {}
            snaps = {0: lrn.thermo()}
            i = 0
            for ep in points:
                t0 = time.perf_counter()
                while i < ep["after_n"]:
                    lrn.observe(np.asarray(stream[i], dtype=float))
                    i += 1
                train_s += time.perf_counter() - t0
                if i not in snaps:
                    snaps[i] = lrn.thermo()
                w = ep["world"]
                rng = rng_test(ts, ls) if final else rng_val(ts)
                s, items, probs, sec = evaluate(lrn, sets[w], task["priors"][w], n_bins, rng)
                predict_s += sec
                if final and ep["label"] == "Aprime_after_Aprime":
                    test_probs = probs          # == task["test"] with the same rng (nulls reuse it)
                ev[ep["label"]] = {"bits": s["bits"], "se": s["se"], "circ_err": s["circ_err"],
                                   "per_coord": s["per_coord"], "after_n": ep["after_n"],
                                   "world": w}
                if final:
                    ev[ep["label"]]["_items"] = items
            t0 = time.perf_counter()
            while i < n_stream:
                lrn.observe(np.asarray(stream[i], dtype=float))
                i += 1
            train_s += time.perf_counter() - t0
            out["eval_points"] = {k: {kk: vv for kk, vv in v.items() if kk != "_items"}
                                  for k, v in ev.items()}
            if snaps.get(0) is not None:
                seg = {}
                bounds = [0] + [s["end"] for s in task["segments"]]
                for sg, a, b in zip(task["segments"], bounds[:-1], bounds[1:]):
                    if a in snaps and b in snaps:
                        seg[sg["name"]] = {k: snaps[b][k] - snaps[a][k]
                                           for k in ("Q_bath", "W_param", "W_clamp", "dS_med")}
                out["segment_ledger"] = seg
            if final:
                fin = ev["Aprime_after_Aprime"]
                out["test"] = {k: fin[k] for k in ("bits", "se", "circ_err", "per_coord")}
                out["_items"] = {lab: v["_items"] for lab, v in ev.items()}
            else:
                vals = [ev[p["label"]]["bits"] for p in points]
                out["val_score"] = float(np.mean(vals))
                out["val"] = out["eval_points"]
        else:
            t0 = time.perf_counter()
            for x in stream:
                lrn.observe(np.asarray(x, dtype=float))
            train_s += time.perf_counter() - t0
            if final:
                s, items, probs, sec = evaluate(lrn, task["test"], task["prior"], n_bins,
                                                rng_test(ts, ls))
                predict_s += sec
                out["test"] = {k: s[k] for k in ("bits", "se", "circ_err", "per_coord")}
                out["_items"] = {"test": items}
                test_probs = probs
                if name == "T3":
                    sv, _, _, sec = evaluate(lrn, task["val"], task["prior"], n_bins, rng_val(ts))
                    predict_s += sec
                    out["val_in_distribution"] = {k: sv[k] for k in ("bits", "se", "circ_err")}
            else:
                s, _, _, sec = evaluate(lrn, task["val"], task["prior"], n_bins, rng_val(ts))
                predict_s += sec
                out["val_score"] = s["bits"]
                out["val"] = {k: s[k] for k in ("bits", "se", "circ_err", "per_coord")}

        th = lrn.thermo()
        out["thermo"] = thermo_totals(th)
        out["thermo_full"] = sanitize(th) if th is not None else None
        out.update(learner_extras(lrn))
        if final:
            out["efficiency"] = efficiency(out["test"]["bits"],
                                           untrained["bits"] if untrained else None, th, n_stream)
            out["n_stream"] = n_stream

        # --- intervention nulls on the trained A1_replica couplings ----------------------
        if final and job.get("nulls") and hasattr(lrn, "predict_with_params"):
            from negloop.interventions import spectrum_null_params, timeconstant_null_params
            eset = task["test"]
            prior = task["prior"]
            t_nulls = time.perf_counter()
            pr_tr = test_probs          # trained model's test predictions, same predict rng
            nulls = {"trained_bits_same_rng": out["test"]["bits"], "spectrum": [],
                     "timeconstant": []}
            params = lrn.body.params
            for d in range(int(job["null_draws"])):
                for kind, fn in (("spectrum", spectrum_null_params),
                                 ("timeconstant", timeconstant_null_params)):
                    t0 = time.perf_counter()
                    nrng = np.random.default_rng(np.random.SeedSequence([ts, 8, ls, d,
                                                                         0 if kind == "spectrum" else 1]))
                    try:
                        pn, info = fn(params, nrng)
                        s_n, it_n, pr_n, sec = evaluate(lrn, eset, prior, n_bins,
                                                        rng_test(ts, ls), params=pn)
                        diff = paired_info_diff(pr_tr, pr_n, eset[2], prior)
                        keep = {k: v for k, v in info.items()
                                if k in ("spectrum_max_abs_err", "spectrum_max_abs_err_params",
                                         "n_rotations", "residual_diag_max", "target_rate",
                                         "achieved_rate", "rel_mismatch", "scale",
                                         "min_eig_target", "min_eig_null", "note")}
                        nulls[kind].append({"draw": d, "bits": s_n["bits"], "se": s_n["se"],
                                            "circ_err": s_n["circ_err"],
                                            "trained_minus_null": diff["diff"],
                                            "trained_minus_null_se": diff["se"],
                                            "info": keep,
                                            "secs": time.perf_counter() - t0})
                    except Exception as e:  # recorded, not hidden
                        nulls[kind].append({"draw": d, "error": f"{type(e).__name__}: {e}",
                                            "traceback": traceback.format_exc()})
            out["nulls"] = nulls
            out["nulls_s"] = time.perf_counter() - t_nulls

        out["train_s"] = train_s
        out["predict_s"] = predict_s
        out["train_s_per_sample"] = train_s / max(n_stream, 1)
    except Exception as e:
        out["error"] = f"{type(e).__name__}: {e}"
        out["traceback"] = traceback.format_exc()
    out["wall_s"] = time.perf_counter() - t_start
    out["cpu_s"] = time.process_time() - c_start
    return out


# ---------------------------------------------------------------------------
# planning and scheduling
# ---------------------------------------------------------------------------


def draw_candidates(arm: str, k: int, selection_seed: int):
    """The first k entries of ONE fixed random permutation of hp_space (seeded by
    selection_seed only). Nested in k: the k=3 candidates are the first 3 of the k=6 ones, so a
    smaller symmetric budget is a prefix of a larger one. Arms with equal-size grids get the
    same indices (identical candidates when the grids are identical)."""
    space = ARMS[arm].hp_space()
    n = len(space)
    rng = np.random.default_rng(int(selection_seed))
    kk = min(int(k), n)
    idx = rng.permutation(n)[:kk]
    return [(int(i), json.loads(json.dumps(space[int(i)]))) for i in idx], n


def est_cost(arm: str, hp: dict, n_stream: int, n_items: int, n_vis: int = 6) -> float:
    """Expected job seconds (queue ordering only): train samples + predicted items."""
    nh = hp.get("n_hid")
    scale = 1.0 if nh is None else (n_vis + nh) / 18.0
    return (COST_PER_SAMPLE.get(arm, 0.01) * scale * n_stream
            + COST_PER_ITEM.get(arm, 0.015) * scale * n_items)


def summarize_arm(arm: str, finals: list, bayes_test: dict) -> dict:
    ok = [r for r in finals if r.get("error") is None]

    def ms(vals):
        v = [x for x in vals if x is not None and math.isfinite(x)]
        if not v:
            return {"mean": None, "sd": None, "n": 0}
        return {"mean": float(np.mean(v)), "sd": float(np.std(v, ddof=1)) if len(v) > 1 else None,
                "n": len(v)}

    s = {"n_ok": len(ok), "n_failed": len(finals) - len(ok),
         "test_bits": ms([r["test"]["bits"] for r in ok]),
         "test_bits_item_se_mean": ms([r["test"]["se"] for r in ok])["mean"],
         "circ_err": ms([r["test"]["circ_err"] for r in ok]),
         "untrained_test_bits": ms([r["untrained_test"]["bits"] for r in ok
                                    if r.get("untrained_test")]),
         "bayes_ceiling_test_bits": bayes_test.get("bits"),
         "runtime_wall_s": ms([r["wall_s"] for r in ok]),
         "train_s": ms([r["train_s"] for r in ok]),
         "predict_s": ms([r["predict_s"] for r in ok]),
         "n_params": ms([r["n_params"] for r in ok]),
         "memory_bytes": ms([r["memory_bytes"] for r in ok])}
    if s["test_bits"]["mean"] is not None and bayes_test.get("bits") is not None:
        s["gap_to_bayes_bits"] = bayes_test["bits"] - s["test_bits"]["mean"]
    if ok and ok[0].get("thermo") is not None:
        for key in ("Q_bath", "W_param", "W_clamp", "dU_total", "dS_med", "closure_residual",
                    "closure_rel"):
            s[key] = ms([r["thermo"].get(key) for r in ok])
        s["n_chains"] = ok[0]["thermo"].get("n_chains")
        if "Q_ratio_to_ref" in ok[0]["thermo"]:
            s["Q_ratio_to_ref"] = ms([r["thermo"].get("Q_ratio_to_ref") for r in ok])
    else:
        s["thermo"] = None
    for key in ("efficiency", "efficiency_gain", "efficiency_per_chain", "dS_med_per_sample"):
        s[key] = ms([r["efficiency"].get(key) for r in ok if r.get("efficiency")])
    if ok and "eval_points" in ok[0]:
        s["eval_points"] = {lab: ms([r["eval_points"][lab]["bits"] for r in ok])
                            for lab in ok[0]["eval_points"]}
    if ok and "val_in_distribution" in ok[0]:
        s["val_in_distribution_bits"] = ms([r["val_in_distribution"]["bits"] for r in ok])
    if ok and ok[0].get("nulls"):
        for kind in ("spectrum", "timeconstant"):
            rows = [d for r in ok for d in r["nulls"][kind] if "error" not in d]
            s[f"null_{kind}_bits"] = ms([d["bits"] for d in rows])
            s[f"null_{kind}_trained_minus_null"] = ms([d["trained_minus_null"] for d in rows])
            s[f"null_{kind}_n_errors"] = sum(1 for r in ok for d in r["nulls"][kind] if "error" in d)
    return s


def bayes_block(task: dict) -> dict:
    """Bayes ceilings on the test (and val) sets, from the known generative model."""
    from negloop.metrics import bayes_ceiling
    nb = int(task["n_bins"])
    out = {}
    if task["name"] == "T1":
        cue, mask, tg = task["test"]
        out["test"] = bayes_ceiling(task["test_world"], cue, mask, tg, task["prior"], nb)
        cue, mask, tg = task["val"]
        out["val"] = bayes_ceiling(task["world"], cue, mask, tg, task["prior"], nb)
    elif task["name"] == "T2":
        out["eval_points_test"] = {}
        out["eval_points_val"] = {}
        for ep in task["eval_points"]:
            w = ep["world"]
            for split, sets, key in (("test", task["test_sets"], "eval_points_test"),
                                     ("val", task["val_sets"], "eval_points_val")):
                cue, mask, tg = sets[w]
                out[key][ep["label"]] = bayes_ceiling(task["worlds"][w], cue, mask, tg,
                                                      task["priors"][w], nb)
        out["test"] = out["eval_points_test"]["Aprime_after_Aprime"]
    else:  # T3
        cue, mask, tg = task["test"]
        out["test_heldout_world"] = bayes_ceiling(task["worlds"]["heldout"], cue, mask, tg,
                                                  task["prior"], nb)
        out["test_factorized"] = bayes_ceiling(task["worlds"]["factorized"], cue, mask, tg,
                                               task["prior"], nb)
        out["test_train_world_lookup"] = bayes_ceiling(task["worlds"]["train"], cue, mask, tg,
                                                       task["prior"], nb)
        out["test"] = out["test_factorized"]
        cue, mask, tg = task["val"]
        out["val_train_world"] = bayes_ceiling(task["worlds"]["train"], cue, mask, tg,
                                               task["prior"], nb)
        out["val_factorized"] = bayes_ceiling(task["worlds"]["factorized"], cue, mask, tg,
                                              task["prior"], nb)
    return out


DEFINITIONS = {
    "info_bits": "metrics.predictive_info_bits: mean over items and target coords of log2 p(bin_true)"
                 " - log2 prior(bin_true), every probability floored at 1e-4 and renormalised; prior ="
                 " Laplace-smoothed empirical marginal of the target coords over the TRAIN stream"
                 " (T2: over that world's own training segment).",
    "test_bits sd": "sample sd (ddof 1) over final learner seeds; item-level SE per seed is in per_seed.",
    "circ_err": "metrics.circular_error: mean |wrap(circular mean of predictive over bin centres - truth)|, rad.",
    "I_nats_per_coord": "ln2 * test info_bits (nats per target coordinate, relative to the prior).",
    "dS_med_per_sample": "ledger dS_med (= Q_bath / T, k_B = 1, heat into the bath summed over ALL chains"
                         " of the apparatus during observe()) divided by n_stream = len(train_stream).",
    "efficiency": "I_nats_per_coord / dS_med_per_sample = n_stream * I_nats / dS_med; units: nats per target"
                  " coord per (k_B per training sample). null for arms without a ledger or dS <= 0."
                  " NOT the Goldt-Seifert eta (not bounded by 1; Delta S_sys not measured).",
    "efficiency_gain": "ln2 * (test bits - untrained test bits) / dS_med_per_sample; untrained = the arm's"
                       " own state before any observe(), same test set and predict rng.",
    "efficiency_per_chain": "I_nats_per_coord / (dS_med_per_sample / n_chains).",
    "selection": "k candidates drawn without replacement from hp_space with one fixed selection seed for"
                 " every arm; trained with learner seed SELECT_LEARNER_SEED; selected by val bits (T2: mean"
                 " over the 4 eval points; T3: in-distribution val). Tied arms use A1_replica's winner.",
    "nulls": "spectrum_null_params / timeconstant_null_params applied to the trained A1_replica params of"
             " each final seed, scored with the same predict rng as the trained model; trained_minus_null"
             " is the paired difference over test items.",
}


class TaskRun:
    """Planning and bookkeeping for one task inside a (possibly multi-task) invocation."""

    def __init__(self, name: str, args, arms: list, tied: dict, select_arms: list, extra: dict,
                 out_path: str):
        task_cfg = {"n_train": int(args.stream_len)}
        if args.n_val:
            task_cfg["n_val"] = int(args.n_val)
        if args.n_test:
            task_cfg["n_test"] = int(args.n_test)
        self.name = name
        self.args = args
        self.spec = {"name": name, "cfg": task_cfg, "seed": int(args.task_seed)}
        self.task = get_task(self.spec)
        self.bayes = bayes_block(self.task)
        self.n_stream = len(self.task["train_stream"])
        n_val, n_test = len(self.task["val"][0]), len(self.task["test"][0])
        self.n_items_sel = (4 if name == "T2" else 1) * n_val
        self.n_items_fin = ({"T1": 1, "T2": 4, "T3": 1}[name] * n_test
                            + (n_val if name == "T3" else 0)
                            + (0 if args.no_untrained else n_test))
        self.n_test = n_test
        self.arms, self.tied, self.select_arms, self.extra = arms, tied, select_arms, extra
        self.out_path = out_path
        self.cands, self.space_sizes = {}, {}
        for a in select_arms:
            self.cands[a], self.space_sizes[a] = draw_candidates(a, args.k, args.selection_seed)
        self.sel_results = {a: [] for a in select_arms}
        self.fin_results = {a: [] for a in arms}
        self.selected = {}

    def select_jobs(self):
        out = []
        for a in self.select_arms:
            for ci, hp in self.cands[a]:
                job = {"kind": "select", "arm": a, "cand_idx": ci, "hp": hp, "task": self.name,
                       "learner_seed": SELECT_LEARNER_SEED, "task_spec": self.spec,
                       "extra_cfg": self.extra.get(a)}
                pri = est_cost(a, hp, self.n_stream, self.n_items_sel)
                if a in self.tied.values():
                    pri *= 1.5          # gates the tied arms' finals
                out.append((pri, job))
        return out

    def final_jobs(self, a, hp):
        args = self.args
        jobs = []
        for s in range(int(args.seeds)):
            nul = a == "A1_replica" and args.null_draws > 0
            job = {"kind": "final", "arm": a, "hp": hp, "learner_seed": s, "task": self.name,
                   "task_spec": self.spec, "extra_cfg": self.extra.get(a), "nulls": nul,
                   "null_draws": int(args.null_draws), "untrained": not args.no_untrained}
            pri = est_cost(a, hp, self.n_stream,
                           self.n_items_fin + (2 * args.null_draws * self.n_test if nul else 0))
            jobs.append((pri, job))
        return jobs

    def choose(self, a):
        best, best_v = None, -np.inf
        for r in sorted(self.sel_results[a], key=lambda r: r["cand_idx"]):
            v = r.get("val_score")
            if r.get("error") is None and v is not None and math.isfinite(v) and v > best_v:
                best, best_v = r, v
        return best

    def on_result(self, job, r, log):
        """Record a finished job; return newly ready jobs."""
        a = job["arm"]
        new = []
        tag = f"{self.name} "
        if job["kind"] == "select":
            self.sel_results[a].append(r)
            vs = r.get("val_score")
            log(f"{tag}select {a:20s} cand {job['cand_idx']:3d} val "
                f"{'ERR ' + str(r['error']) if r.get('error') else _fmt(vs, '+.4f', 'n/a')} "
                f"({r.get('wall_s', float('nan')):.1f}s)")
            if len(self.sel_results[a]) == len(self.cands[a]):
                best = self.choose(a)
                self.selected[a] = best
                if best is None:
                    log(f"{tag}SELECTION FAILED for {a}: every candidate errored or was non-finite")
                    return new
                log(f"{tag}selected {a}: cand {best['cand_idx']} hp {best['hp']} "
                    f"val {best['val_score']:+.4f}")
                followers = [a] if a in self.arms else []
                followers += [t for t, src in self.tied.items() if src == a]
                for f in followers:
                    new.extend(self.final_jobs(f, best["hp"]))
        else:
            self.fin_results[a].append(r)
            tb = r.get("test", {}).get("bits") if not r.get("error") else None
            log(f"{tag}final  {a:20s} seed {job['learner_seed']} test "
                f"{'ERR ' + str(r['error']) if r.get('error') else _fmt(tb, '+.4f', 'n/a')} "
                f"({r.get('wall_s', float('nan')):.1f}s)")
        return new

    def assemble(self, workers, wall_s, log_lines):
        args, task = self.args, self.task
        per_item = {}
        result = {"meta": {"task": self.name, "task_seed": args.task_seed,
                           "n_stream": self.n_stream, "n_val": len(task["val"][0]),
                           "n_test": len(task["test"][0]), "k": args.k, "seeds": args.seeds,
                           "null_draws": args.null_draws, "untrained_eval": not args.no_untrained,
                           "selection_seed": args.selection_seed,
                           "select_learner_seed": SELECT_LEARNER_SEED,
                           "final_learner_seeds": list(range(int(args.seeds))),
                           "workers": workers, "quick": bool(args.quick), "tied": self.tied,
                           "kv_capacity_override": args.kv_capacity,
                           "target_idx": [int(v) for v in task["target_idx"]],
                           "tasks_in_invocation": args.task,
                           "wall_s_invocation": wall_s,
                           "python": platform.python_version(), "numpy": np.__version__,
                           "platform": platform.platform(), "cpu_count": os.cpu_count(),
                           "loadavg_end": list(os.getloadavg()) if hasattr(os, "getloadavg") else None,
                           "argv": sys.argv},
                  "definitions": DEFINITIONS, "bayes": self.bayes, "arms": {}, "checks": {}}
        bayes_test = self.bayes["test"]
        for a in self.arms:
            entry = {}
            if a in self.tied:
                src = self.tied[a]
                b = self.selected.get(src)
                entry["selection"] = {"mode": f"tied:{src}", "k": 0,
                                      "selected_hp": b["hp"] if b else None,
                                      "source_cand_idx": b["cand_idx"] if b else None,
                                      "selection_job_s_total": 0.0}
            else:
                rows = sorted(self.sel_results[a], key=lambda r: r["cand_idx"])
                b = self.selected.get(a)
                entry["selection"] = {
                    "mode": "symmetric", "k": len(self.cands[a]),
                    "hp_space_size": self.space_sizes[a], "k_capped": len(self.cands[a]) < args.k,
                    "candidates": [{"cand_idx": r["cand_idx"], "hp": r["hp"],
                                    "val_score": r.get("val_score"), "val": r.get("val"),
                                    "error": r.get("error"), "traceback": r.get("traceback"),
                                    "wall_s": r.get("wall_s"), "train_s": r.get("train_s"),
                                    "predict_s": r.get("predict_s"), "cpu_s": r.get("cpu_s"),
                                    "n_params": r.get("n_params"), "thermo": r.get("thermo")}
                                   for r in rows],
                    "selected_cand_idx": b["cand_idx"] if b else None,
                    "selected_hp": b["hp"] if b else None,
                    "selected_val_score": b["val_score"] if b else None,
                    "selection_job_s_total": float(sum(r.get("wall_s", 0.0) for r in rows))}
            fins = sorted(self.fin_results[a], key=lambda r: r["seed"])
            for r in fins:
                its = r.pop("_items", None)
                if its is not None:
                    for lab, v in its.items():
                        per_item[f"{a}/seed{r['seed']}/{lab}"] = np.asarray(v, dtype=np.float32)
            entry["per_seed"] = fins
            entry["summary"] = summarize_arm(a, fins, bayes_test)
            entry["summary"]["final_job_s_total"] = float(sum(r.get("wall_s", 0.0) for r in fins))
            entry["summary"]["all_job_s_total"] = (entry["summary"]["final_job_s_total"]
                                                   + entry["selection"]["selection_job_s_total"])
            result["arms"][a] = entry
        for a in self.select_arms:
            if a not in self.arms:          # dependency-only selection (for tied arms)
                rows = sorted(self.sel_results[a], key=lambda r: r["cand_idx"])
                result.setdefault("dependency_selections", {})[a] = {
                    "candidates": [{"cand_idx": r["cand_idx"], "hp": r["hp"],
                                    "val_score": r.get("val_score"), "error": r.get("error"),
                                    "wall_s": r.get("wall_s")} for r in rows],
                    "selected_hp": self.selected[a]["hp"] if self.selected.get(a) else None}
        # integration check: G's shadow must reproduce the reported A1_replica heat exactly
        if "G_heat_matched" in result["arms"] and "A1_replica" in result["arms"] and \
                self.tied.get("G_heat_matched") == "A1_replica":
            a1 = {r["seed"]: r for r in result["arms"]["A1_replica"]["per_seed"] if not r.get("error")}
            rows = []
            for r in result["arms"]["G_heat_matched"]["per_seed"]:
                if r.get("error") or r["seed"] not in a1 or not r.get("thermo"):
                    continue
                qa = a1[r["seed"]]["thermo"]["Q_bath"]
                qr = r["thermo"].get("Q_ref")
                rows.append({"seed": r["seed"], "Q_A1_replica": qa, "Q_ref_shadow": qr,
                             "abs_diff": None if qr is None else abs(qr - qa),
                             "Q_G": r["thermo"]["Q_bath"],
                             "Q_G_over_Q_A1": r["thermo"]["Q_bath"] / qa if qa else None})
            result["checks"]["G_shadow_equals_A1_replica_heat"] = rows
        result["log"] = log_lines
        with open(self.out_path, "w") as f:
            json.dump(sanitize(result), f, indent=1)
        np.savez_compressed(self.out_path.replace(".json", "_items.npz"), **per_item)
        return result


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--task", default="T1",
                    help="T1, T2, T3 or a comma list (e.g. T1,T2,T3: one shared worker pool)")
    ap.add_argument("--task-seed", type=int, default=0, help="world / task seed")
    ap.add_argument("--arms", default=",".join(ALL_ARMS), help="comma-separated arm names")
    ap.add_argument("--k", type=int, default=6, help="candidates per arm (symmetric)")
    ap.add_argument("--seeds", type=int, default=3, help="final learner seeds")
    ap.add_argument("--stream-len", type=int, default=3000)
    ap.add_argument("--n-val", type=int, default=None)
    ap.add_argument("--n-test", type=int, default=None)
    ap.add_argument("--null-draws", type=int, default=3)
    ap.add_argument("--no-untrained", action="store_true",
                    help="skip the untrained-state test predict (efficiency_gain becomes null)")
    ap.add_argument("--selection-seed", type=int, default=DEFAULT_SELECTION_SEED)
    ap.add_argument("--workers", type=int, default=min(MAX_WORKERS, os.cpu_count() or 1))
    ap.add_argument("--untie", action="store_true",
                    help="select G_heat_matched and I_shuffled independently (no tie to A1_replica)")
    ap.add_argument("--tie", default="",
                    help="extra arms (comma list) to run at A1_replica's selected hp instead of their "
                         "own selection, e.g. B_precise (NOT default: removes that arm's selection "
                         "budget; recorded in the JSON)")
    ap.add_argument("--kv-capacity", type=int, default=None,
                    help="override F_kv capacity (default 4096 = whole stream, NOT memory-matched)")
    ap.add_argument("--quick", action="store_true",
                    help="smoke preset: stream 300, k 2, 1 seed, 1 null draw (explicit flags win)")
    ap.add_argument("--out", default=None, help="output JSON path (single task only)")
    ap.add_argument("--out-dir", default=os.path.join(HERE, "results", "stage1"))
    args = ap.parse_args(argv)

    if args.quick:
        given = set(a.split("=")[0] for a in (argv if argv is not None else sys.argv[1:]))
        if "--stream-len" not in given:
            args.stream_len = 300
        if "--k" not in given:
            args.k = 2
        if "--seeds" not in given:
            args.seeds = 1
        if "--null-draws" not in given:
            args.null_draws = 1
    tasks = [t.strip() for t in args.task.split(",") if t.strip()]
    bad = [t for t in tasks if t not in ("T1", "T2", "T3")]
    if bad or not tasks or len(set(tasks)) != len(tasks):
        ap.error(f"--task must be a list of distinct T1/T2/T3, got {args.task!r}")
    if args.out and len(tasks) > 1:
        ap.error("--out takes one task; use --out-dir for several")
    workers = max(1, min(int(args.workers), MAX_WORKERS))
    arms = [a.strip() for a in args.arms.split(",") if a.strip()]
    unknown = [a for a in arms if a not in ARMS]
    if unknown:
        ap.error(f"unknown arms {unknown}; registered: {sorted(ARMS)}")
    tied = {} if args.untie else {a: t for a, t in TIED_DEFAULT.items() if a in arms}
    for a in [x.strip() for x in args.tie.split(",") if x.strip()]:
        if a not in arms or a == "A1_replica":
            ap.error(f"--tie: {a!r} must be a requested arm other than A1_replica")
        tied[a] = "A1_replica"
    select_arms = [a for a in arms if a not in tied]
    for t in set(tied.values()):
        if t not in select_arms:
            select_arms.append(t)           # dependency: selection only, no finals unless asked
    extra = {}
    if args.kv_capacity is not None:
        extra["F_kv"] = {"capacity": int(args.kv_capacity)}

    t_main = time.perf_counter()
    log_lines = []

    def log(msg):
        line = f"[{time.perf_counter() - t_main:7.1f}s] {msg}"
        print(line, flush=True)
        log_lines.append(line)

    stamp = time.strftime("%Y%m%d_%H%M%S")
    runs = {}
    for t in tasks:
        path = args.out or os.path.join(
            args.out_dir, f"stage1_{t}_ts{args.task_seed}_n{args.stream_len}_k{args.k}_s{args.seeds}"
                          f"{'_quick' if args.quick else ''}_{stamp}.json")
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        runs[t] = TaskRun(t, args, arms, tied, select_arms, extra, path)
    log(f"tasks {tasks} seed {args.task_seed}: n_stream {args.stream_len}, k {args.k}, seeds "
        f"{args.seeds}, workers {workers}, arms {arms}, tied {tied}")

    ready = [pj for t in tasks for pj in runs[t].select_jobs()]
    in_flight = {}
    ctx = mp.get_context("spawn")
    with ProcessPoolExecutor(max_workers=workers, mp_context=ctx) as ex:
        def fill():
            ready.sort(key=lambda pj: -pj[0])
            while ready and len(in_flight) < workers:
                _, job = ready.pop(0)
                in_flight[ex.submit(run_job, job)] = job

        fill()
        while in_flight:
            done, _ = wait(list(in_flight), return_when=FIRST_COMPLETED)
            for fut in done:
                job = in_flight.pop(fut)
                try:
                    r = fut.result()
                except Exception as e:      # worker crash (not an arm error)
                    r = {"kind": job["kind"], "arm": job["arm"], "cand_idx": job.get("cand_idx"),
                         "seed": job["learner_seed"], "hp": job["hp"],
                         "error": f"worker failure {type(e).__name__}: {e}"}
                ready.extend(runs[job["task"]].on_result(job, r, log))
            fill()

    wall = time.perf_counter() - t_main
    for t in tasks:
        res = runs[t].assemble(workers, wall, log_lines)
        print(f"\n[{t}] wrote {runs[t].out_path}")
        print(f"[{t}] Bayes ceiling (test): {res['bayes']['test']['bits']:.4f}   invocation wall "
              f"{wall:.1f}s")
        print(format_table(res, arms))
        chk = res["checks"].get("G_shadow_equals_A1_replica_heat")
        if chk:
            print(f"[{t}] check G shadow heat == A1_replica heat: "
                  + ", ".join(f"seed {c['seed']}: |dQ| {c['abs_diff']:.3g}, Q_G/Q_A1 "
                              f"{c['Q_G_over_Q_A1']:.4f}" for c in chk))
    return runs


def _fmt(v, spec, missing="-"):
    return missing if v is None else format(v, spec)


def _mean(s: dict, key: str):
    v = s.get(key)
    return v.get("mean") if isinstance(v, dict) else None


def format_table(result: dict, arms: list) -> str:
    rows = [f"{'arm':20s} {'sel':>5s} {'test bits (sd)':>18s} {'untrained':>9s} {'circ':>6s} "
            f"{'Q_bath':>10s} {'eff':>10s} {'clos_rel':>9s} {'params':>6s} {'mem B':>7s} "
            f"{'jobs s':>8s}"]
    for a in arms:
        s = result["arms"][a]["summary"]
        sel = result["arms"][a]["selection"]
        tb = s["test_bits"]
        tbs = _fmt(tb["mean"], "+.4f", "n/a")
        if tb["sd"] is not None:
            tbs += f" ({tb['sd']:.3f})"
        rows.append(
            f"{a:20s} {('tied' if sel['mode'] != 'symmetric' else str(sel['k'])):>5s} "
            f"{tbs:>18s} {_fmt(_mean(s, 'untrained_test_bits'), '+.3f', 'n/a'):>9s} "
            f"{_fmt(_mean(s, 'circ_err'), '.3f', 'n/a'):>6s} "
            f"{_fmt(_mean(s, 'Q_bath'), '.4g'):>10s} {_fmt(_mean(s, 'efficiency'), '.4g'):>10s} "
            f"{_fmt(_mean(s, 'closure_rel'), '.1e'):>9s} {_fmt(_mean(s, 'n_params'), '.0f'):>6s} "
            f"{_fmt(_mean(s, 'memory_bytes'), '.0f'):>7s} {s['all_job_s_total']:8.1f}")
    return "\n".join(rows)


if __name__ == "__main__":
    main()

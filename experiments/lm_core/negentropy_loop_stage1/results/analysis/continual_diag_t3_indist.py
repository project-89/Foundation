#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC DIAGNOSTIC (not preregistered; not part of the frozen stage-1 run).

T3 question: in-distribution vs held-out combinations per arm, "does anything compose?". The
frozen run scored held-out combos on TEST (600 items) but in-distribution only on VAL (300 items,
the set the hyperparameters were selected on). This script, with NO tuning (frozen selected hp,
frozen final learner seeds 0-2, frozen task make_task('T3', {'n_train': 3000}, 0), same predict
rng SeedSequence([0, 6, seed, 0])):
  1. retrains each arm on the frozen stream and re-scores the frozen held-out TEST set
     (must reproduce the frozen per-seed bits exactly: reproduction check);
  2. scores a FRESH in-distribution test set: 600 items from the train-combo world, drawn with
     rng SeedSequence([0, 106]) (disjoint from every stream the runner uses: 0-3 task, 5 val
     predict, 6 test predict, 8 nulls);
  3. BLOCK-LOCAL CUE intervention (arms whose predict accepts any mask: the energy arms and the
     KV store): each target is predicted from its OWN block's cues only (coord 2 from coords
     0, 1; coord 5 from coords 3, 4), on both sets. Under the factorised world this removes no
     information about the target's block prototype except the cross-block binding; it tells
     "no within-block knowledge" apart from "cross-block binding interferes". D and E are not
     run on it (their heads/readouts exist only for the fixed task mask, so another mask is
     out of their training distribution or raises).
Exact Bayes references for every set and cue protocol are computed from the known worlds.
B_precise, G, I_frozen, I_shuffled are not run (cost / floors). <= 4 worker processes. Imports
negloop read-only; writes only results/analysis/continual_diag_t3*.{json,npz,log}.
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"

import sys  # noqa: E402

sys.dont_write_bytecode = True

import json  # noqa: E402
import multiprocessing as mp  # noqa: E402
import time  # noqa: E402
import traceback  # noqa: E402
from concurrent.futures import ProcessPoolExecutor, as_completed  # noqa: E402

import numpy as np  # noqa: E402

ROOT = ("/private/tmp/claude-501/-Users-parzival-workspace-oneirocom-project89-wayfaring-06-"
        "intelligence-coherence-lattice-foundation/89541405-bcd3-4b07-922d-bb4d6b4daa5d/"
        "scratchpad/negentropy_loop")
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
A_DIR = ROOT + "/results/analysis"
MAIN_T3 = ROOT + "/results/stage1_main/stage1_T3_ts0_n3000_k4_s3_20260922_151526.json"
KVM_T3 = ROOT + "/results/stage1_kv_matched/stage1_T3_ts0_n3000_k4_s3_20260922_161312.json"
OUT_JSON = A_DIR + "/continual_diag_t3.json"
OUT_NPZ = A_DIR + "/continual_diag_t3_items.npz"
TS = 0
ARMS_RUN = ["A1_onebody", "A1_replica", "C_gaussian_twin", "D_backprop", "E_reservoir_pos",
            "E_reservoir_signed", "F_kv", "F_kv_m456", "H_native_clr"]
BLOCK_LOCAL = {"A1_onebody", "A1_replica", "C_gaussian_twin", "F_kv", "F_kv_m456", "H_native_clr"}
COST = {"A1_replica": 150, "H_native_clr": 105, "A1_onebody": 72, "C_gaussian_twin": 68,
        "E_reservoir_pos": 40, "E_reservoir_signed": 40, "F_kv": 10, "F_kv_m456": 10,
        "D_backprop": 2}
# block-local protocols: (observed coords, target coord, index of target among masked coords)
BL = {"c2": ([0, 1], 2), "c5": ([3, 4], 5)}
_T = {}


def get():
    if "t" not in _T:
        from negloop.world import _eval_set, make_task
        t = make_task("T3", {"n_train": 3000}, TS)
        r = np.random.default_rng(np.random.SeedSequence([TS, 106]))
        es, lab = _eval_set(t["worlds"]["train"], 600, t["cue_mask"], r)
        t["indist_test"], t["indist_labels"] = es, lab
        _T["t"] = t
    return _T["t"]


def rng_test(ls):
    return np.random.default_rng(np.random.SeedSequence([TS, 6, int(ls), 0]))


def arm_cfg(cls, hp, task, extra):
    cfg = json.loads(json.dumps(hp))
    if "target_idx" in cls.defaults:
        cfg["target_idx"] = [int(v) for v in task["target_idx"]]
    if extra:
        cfg.update(extra)
    return cfg


def block_local_set(eset, obs):
    cue, mask, tg = eset
    m = np.zeros_like(mask)
    m[obs] = True
    c = np.where(m[None, :], cue, 0.0)
    return c, m


def score_full(predict, eset, prior, n_bins, rng):
    from negloop.metrics import predictive_info_items
    cue, mask, tg = eset
    probs = predict(cue, mask, n_bins, rng)
    it = predictive_info_items(probs, tg, prior)            # (m, 2): coords 2, 5
    return it.astype(np.float32)


def score_block_local(predict, eset, prior, n_bins, ls):
    """(m, 2) per-item bits for coords 2 and 5, each predicted from its own block's cues."""
    from negloop.metrics import predictive_info_items
    cue_full, mask_full, tg = eset
    out = np.zeros((len(cue_full), 2))
    for k, (name, (obs, tcoord)) in enumerate(BL.items()):
        c, m = block_local_set(eset, obs)
        probs = predict(c, m, n_bins, rng_test(ls) if ls is not None else None)
        tgt_coords = np.flatnonzero(~m)
        j = int(np.flatnonzero(tgt_coords == tcoord)[0])
        out[:, k] = predictive_info_items(probs[:, [j], :], tg[:, [k]], prior[[k]])[:, 0]
    return out.astype(np.float32)


def run_job(job):
    t0 = time.perf_counter()
    out = {"arm": job["arm"], "seed": job["seed"], "error": None}
    try:
        from negloop.learners import ARMS
        t = get()
        base = "F_kv" if job["arm"] == "F_kv_m456" else job["arm"]
        cls = ARMS[base]
        ls = int(job["seed"])
        lrn = cls(int(t["n_vis"]), arm_cfg(cls, job["hp"], t, job.get("extra")), ls)
        ts = time.perf_counter()
        for x in t["train_stream"]:
            lrn.observe(np.asarray(x, dtype=float))
        out["train_s"] = time.perf_counter() - ts
        nb, prior = int(t["n_bins"]), t["prior"]
        items = {"held_full": score_full(lrn.predict, t["test"], prior, nb, rng_test(ls)),
                 "indist_full": score_full(lrn.predict, t["indist_test"], prior, nb, rng_test(ls))}
        if job["arm"] in BLOCK_LOCAL:
            items["held_block"] = score_block_local(lrn.predict, t["test"], prior, nb, ls)
            items["indist_block"] = score_block_local(lrn.predict, t["indist_test"], prior, nb, ls)
        out["bits"] = {k: float(v.mean()) for k, v in items.items()}
        out["per_coord"] = {k: [float(x) for x in v.mean(0)] for k, v in items.items()}
        out["_items"] = items
    except Exception as e:
        out["error"] = f"{type(e).__name__}: {e}"
        out["traceback"] = traceback.format_exc()
    out["wall_s"] = time.perf_counter() - t0
    return out


def bayes_refs():
    t = get()
    nb, prior = int(t["n_bins"]), t["prior"]
    refs, items = {}, {}
    for sname, eset in (("held", t["test"]), ("indist", t["indist_test"])):
        for wname in ("train", "heldout", "factorized"):
            w = t["worlds"][wname]
            it = score_full(lambda c, m, n, r: w.bayes_predict(c, m, n), eset, prior, nb, None)
            items[f"{sname}_full/{wname}"] = it
            itb = score_block_local(lambda c, m, n, r: w.bayes_predict(c, m, n), eset, prior, nb,
                                    None)
            items[f"{sname}_block/{wname}"] = itb
    for k, v in items.items():
        refs[k] = {"bits": float(v.mean()), "per_coord": [float(x) for x in v.mean(0)]}
    return refs, items


def main():
    d = json.load(open(MAIN_T3))
    k = json.load(open(KVM_T3))
    hps = {a: d["arms"][a]["selection"]["selected_hp"] for a in d["arms"]}
    hps["F_kv_m456"] = k["arms"]["F_kv"]["selection"]["selected_hp"]
    extra = {"F_kv_m456": {"capacity": 456}}
    jobs = [{"arm": a, "seed": s, "hp": hps[a], "extra": extra.get(a)}
            for a in ARMS_RUN for s in (0, 1, 2)]
    jobs.sort(key=lambda j: -COST.get(j["arm"], 30))
    print(f"[POST-HOC T3 diag] {len(jobs)} jobs, 4 workers", flush=True)
    t0 = time.perf_counter()
    refs, ref_items = bayes_refs()
    for kk, v in refs.items():
        print(f"bayes {kk:28s} {v['bits']:+.4f} {np.round(v['per_coord'], 4).tolist()}", flush=True)
    results = []
    with ProcessPoolExecutor(max_workers=4, mp_context=mp.get_context("spawn")) as ex:
        futs = [ex.submit(run_job, j) for j in jobs]
        for f in as_completed(futs):
            r = f.result()
            results.append(r)
            print(f"{time.perf_counter()-t0:7.1f}s {r['arm']:18s} s{r['seed']} err={r['error']} "
                  f"{ {kk: round(v, 4) for kk, v in (r.get('bits') or {}).items()} } "
                  f"({r['wall_s']:.1f}s)", flush=True)
    npz = {f"bayes/{kk}": v for kk, v in ref_items.items()}
    for r in results:
        for kk, v in (r.pop("_items", None) or {}).items():
            npz[f"{r['arm']}/seed{r['seed']}/{kk}"] = v
    t = get()
    npz["labels/held"] = np.asarray(t["test_labels"])
    npz["labels/indist"] = np.asarray(t["indist_labels"])
    np.savez_compressed(OUT_NPZ, **npz)
    meta = {"label": "EXPLORATORY / POST-HOC diagnostic; not preregistered",
            "frozen_sources": [MAIN_T3, KVM_T3],
            "indist_test_rng": "SeedSequence([0, 106]), 600 items from worlds['train']",
            "predict_rng": "SeedSequence([0, 6, learner_seed, 0])",
            "block_local": {k: {"observed": v[0], "target": v[1]} for k, v in BL.items()},
            "wall_s": time.perf_counter() - t0}
    json.dump({"meta": meta, "bayes": refs,
               "results": sorted(results, key=lambda r: (r["arm"], r["seed"]))},
              open(OUT_JSON, "w"), indent=1, default=float)
    print("wrote", OUT_JSON, OUT_NPZ, f"wall {meta['wall_s']:.0f}s", flush=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""v0.14 DEV runner (no registration, no custody): runs suites_v014 (and selected v0.13 suites) for named learner classes
on DEV seeds and writes one JSON per (class, suite, seed) to artifacts/v014_dev/<tag>/. The candidate is built exactly as
gate_v013.build builds its arms (the v0.9.2 builder, then the learner class swapped in)."""
from __future__ import annotations
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import argparse, importlib, json, sys, time  # noqa: E401,E402
import multiprocessing as mp  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gate_v013 as G13  # noqa: E402  (installs the v0.13 harness hooks)
import suites_v013 as S13  # noqa: E402
import suites_v014 as S14  # noqa: E402

V13_SUITES = {"r3x13": lambda b, s, p: S13.suite_r3x13(b, s, p, keys=(21, 22, 23)),
              "carrier13": S13.suite_carrier13, "similar": lambda b, s, p: S13.suite_similar(b, s, p, rho=0.8)}


def load_class(spec):
    mod, cls = spec.split(":")
    return getattr(importlib.import_module(mod), cls)


def make_build(spec):
    cls = load_class(spec)

    def b(seed):
        org, lr0 = G13.G11._V092_BUILD(G13.GR.CAND, "native", seed, 80)
        lr = cls.__new__(cls); lr._org_ref = None; lr.__dict__.update(lr0.__dict__)
        return org, lr
    return b


def arm_for(spec):
    """Register the class as a gate_v013 arm so the arm-based W1 suites (bandit with R5 revision, chain) can build it."""
    cls = load_class(spec)
    name = f"dev14:{cls.__name__}"
    G13.ARMS[name] = dict(kind="osc", v013=cls, roles=("native",), suites=("bandit", "chain"))
    return name


ARM_SUITES = {"bandit": lambda arm, s, p: G13.G11.suite_bandit(arm, "native", s, p),
              "chain": lambda arm, s, p: G13.G.suite_chain(arm, "native", s, p),
              "G1": lambda arm, s, p: G13.G.suite_factor(arm, "native", s, p, "G1"),
              "G2": lambda arm, s, p: G13.G.suite_factor(arm, "native", s, p, "G2")}


def run_job(job):
    spec, suite, seed, per_cue, outdir = job
    t0 = time.time()
    if suite in ARM_SUITES:
        G13._BUILT.clear()
        res = ARM_SUITES[suite](arm_for(spec), seed, per_cue)
        if G13._BUILT:                                    # decision trace of the (last) learner the suite built
            lr = G13._BUILT[-1]
            res["learner_counters"] = {k: int(getattr(lr, k, 0) or 0) for k in (
                "cusum_reopens", "superseded", "misroute_defers", "splits_made", "split_routes", "persistence_revisions",
                "protected_failures", "released", "refused_evict", "recycled", "encode_resettles", "slow_elims",
                "consol_hits", "reengaged", "reengage_refused", "reconsolidated", "cons_near", "split_inherits",
                "split_reads", "recon_registers", "provisional_commits", "cons_kept", "demoted", "strong_changes",
                "nb_calls", "nb_agree", "nb_fallback", "pr_calls", "pr_agree",
                "di_calls", "di_agree", "di_store", "di_novel", "di_hop", "pc_extra", "pc_missing", "floor_writes",
                "floor_auth",
                "sup_extra", "topups", "topup_writes", "topup_capped", "topup_checks", "rel_writes", "iv_claims", "iv_changed", "iv_units", "early_demotes", "near_marks", "near_release_guarded", "untested_protects", "angular_tests", "release_refused", "committed_first_routes", "excess_reroutes", "commit_rekeys", "dup_freed", "split_room_recycles", "split_room_releases", "own_floored", "split_revisions", "superseded", "split_read_masks", "cotenant_splits", "ci_spares_freed", "ci_dups_merged", "ci_purity_tests", "ci_purity_splits", "pop_merges", "pop_merge_checks")}
            res["cons_checks"] = [list(x) for x in getattr(lr, "cons_checks", [])][-80:]
            res["near_checks"] = [list(x) for x in getattr(lr, "near_checks", [])][-80:]
            res["sep_checks"] = [list(x) for x in getattr(lr, "sep_checks", [])][-80:]
            res["id_checks"] = [list(x) for x in getattr(lr, "id_checks", [])][-80:]
            res["authority"] = sorted(int(v) for v in getattr(lr, "authority", set()))
    else:
        fn = S14.SUITES.get(suite) or V13_SUITES[suite]
        res = fn(make_build(spec), seed, per_cue)
    secs = round(time.time() - t0, 1)
    name = f"{spec.split(':')[1]}_{suite}_{seed}.json"
    json.dump({"class": spec, "suite": suite, "seed": seed, "per_cue": per_cue, "secs": secs, "result": res},
              open(os.path.join(outdir, name), "w"), indent=1, default=float)
    return name, secs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--classes", nargs="+", default=["learners_v013_dev:V013d"])
    ap.add_argument("--suites", nargs="+", default=["composed", "capacity", "similar14"])
    ap.add_argument("--seeds", type=int, nargs="+", default=[101, 102, 103, 104])
    ap.add_argument("--per-cue", type=int, default=96)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--tag", required=True)
    a = ap.parse_args()
    outdir = os.path.join(HERE, "artifacts", "v014_dev", a.tag)
    os.makedirs(outdir, exist_ok=True)
    jobs = [(c, s, sd, a.per_cue, outdir) for c in a.classes for s in a.suites for sd in a.seeds]
    jobs.sort(key=lambda j: {"capacity": 0, "composed": 1}.get(j[1], 2))       # longest first
    print(json.dumps({"tag": a.tag, "jobs": len(jobs)}), flush=True)
    with mp.get_context("spawn").Pool(a.workers, maxtasksperchild=1) as pool:
        for name, secs in pool.imap_unordered(run_job, jobs):
            print(json.dumps({"done": name, "secs": secs}), flush=True)


if __name__ == "__main__":
    main()

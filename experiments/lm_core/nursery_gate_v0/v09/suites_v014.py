"""v0.14 dev suites (inputs: v0.13 Decision 1d8dcc19 / Review ad8075a4 next-leg list). Every A/B quantity pooled over the
5 registered evaluation draws.
- composed:  the Gate's R3 + R4 sequence composed with REAL fresh-process restarts: A; save / terminate / restart; B;
             save / terminate / restart; retest A and B. (The v0.13 Decision: "A, restart, B, retest A was never run".)
- capacity:  A24 (24 cues) pooled over 5 draws, plus the slow store ALONE (every register ablated), registers committed,
             per-cue accuracy and register ownership. Diagnoses whether the overflow beyond the 16 registers is a slow-
             store capacity limit or a missing consolidate-then-release cycle.
- similar14: suite_similar (rho = 0.8) plus the identity-test log (the failing-group match vs the LOO floor at each
             reopen check) and the supersede counter, to see where "same stimulus, rule changed" is concluded."""
import json, os, pickle, subprocess, sys, tempfile
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gate_v092 as GR  # noqa: E402
import suites_v012 as S12  # noqa: E402
import suites_v013 as S13  # noqa: E402
from world1 import make_bandit_world  # noqa: E402
import organism_w1 as ow  # noqa: E402
G = GR.G
_pooled_acc = S12._pooled_acc


def _pooled_world(lr, org, world, which):
    keys = S12.KA if which == "A" else S12.KB
    res = [G.evaluate(lr, org, world, which, k) for k in keys]
    per = {int(c): float(np.mean([r[1][c] for r in res])) for c in res[0][1]}
    return float(np.mean([r[0] for r in res])), per


def _step(mode, org, lr, seed, per_cue, **world_kw):
    with tempfile.TemporaryDirectory() as d:
        src, dst = os.path.join(d, "in.pkl"), os.path.join(d, "out.pkl")
        pickle.dump({"org": org.checkpoint_bytes(), "lr": pickle.dumps(lr, protocol=5)}, open(src, "wb"), protocol=5)
        spec = dict(mode=mode, seed=seed, per_cue=per_cue, **world_kw)
        args = [sys.executable, "-I", "-B", os.path.join(HERE, "composed_step_v014.py"), json.dumps(spec), src]
        if mode == "trainB":
            args.append(dst)
        res = subprocess.run(args, check=True, capture_output=True, text=True)
        out = json.loads(res.stdout.strip().splitlines()[-1])
        state = None
        if mode == "trainB":
            blob = pickle.load(open(dst, "rb"))
            state = (blob["org"], blob["lr"])
        return out, state


def suite_composed(build, seed, per_cue):
    world = make_bandit_world(seed)
    org, lr = build(seed)
    rng, rr = np.random.default_rng([seed, 7]), np.random.default_rng([seed, 8])
    out = {"A_pre": _pooled_acc(lr, org, world, "A"), "B_pre": _pooled_acc(lr, org, world, "B"), "parent_pid": os.getpid()}
    G.train(lr, org, world, world.cues("A"), per_cue, rng, rr, False)
    out["A_after_A"] = _pooled_acc(lr, org, world, "A")
    s1, state = _step("trainB", org, lr, seed, per_cue)                    # restart 1, then B, in a fresh process
    out.update({k: s1[k] for k in ("A_restart", "A_after_B", "B_after_B")}); out["pid_1"] = s1["pid"]
    org2 = ow.Organism.from_checkpoint(state[0]); lr2 = pickle.loads(state[1])
    s2, _ = _step("eval", org2, lr2, seed, per_cue)                        # restart 2, retest A and B
    out.update({"A_final": s2["A"], "B_final": s2["B"], "A_final_per_cue": s2["A_per_cue"], "pid_2": s2["pid"]})
    gA, gB = out["A_after_A"] - out["A_pre"], out["B_after_B"] - out["B_pre"]
    for k in ("A_restart", "A_after_B", "A_final"):
        out[f"{k}_kept"] = (out[k] - out["A_pre"]) / gA if gA > 0 else None
    out["B_final_kept"] = (out["B_final"] - out["B_pre"]) / gB if gB > 0 else None
    base = {c: v for c, v in s1["A_restart_per_cue"].items()}
    out["A_final_cue_worst_drop"] = float(max(base[c] - out["A_final_per_cue"][c] for c in base))
    out["fresh_processes"] = len({out["parent_pid"], out["pid_1"], out["pid_2"]}) == 3
    return out


def suite_capacity(build, seed, per_cue, n_a=24):
    world = make_bandit_world(seed, n_a=n_a)
    org, lr = build(seed)
    T0 = None if org.T is None else org.T.copy()
    Tr0 = getattr(lr, "T_rule", None); Tr0 = None if Tr0 is None else np.array(Tr0, copy=True)
    rng, rr = np.random.default_rng([seed, 7, n_a]), np.random.default_rng([seed, 8, n_a])
    out = {"n_a": n_a, "A_pre": _pooled_acc(lr, org, world, "A")}
    G.train(lr, org, world, world.cues("A"), per_cue, rng, rr, False)
    out["A_after"], per = _pooled_world(lr, org, world, "A")
    out["A_per_cue"] = per
    regs = [int(w) for w in np.flatnonzero(lr.carved & lr.committed)]
    out["n_committed"], out["n_carved"] = len(regs), int(lr.carved.sum())
    owner = getattr(lr, "owner", {})
    out["owners"] = {str(w): int(owner.get(w, -1)) for w in regs}
    lr_s, org_s = S12._ablated(lr, org, list(range(len(lr.carved))), False, T0, Tr0)   # every register out: slow store only
    out["slow_store_only"], out["slow_store_only_per_cue"] = _pooled_world(lr_s, org_s, world, "A")
    lr_r, org_r = S12._ablated(lr, org, [], True, T0, Tr0)                              # slow store out: registers only
    out["registers_only"], _ = _pooled_world(lr_r, org_r, world, "A")
    out["n_cues_ge_0p7"] = int(sum(v >= 0.7 for v in per.values()))
    out["archive_len"] = len(getattr(lr, "archive", []) or [])
    for k in ("released", "refused_evict", "consol_hits", "release_refused", "recycled"):
        out[k] = int(getattr(lr, k, 0) or 0)
    out["n_consolidated"] = len(getattr(lr, "consol", {}) or {})
    out["ls_log"] = [list(x) for x in getattr(lr, "ls_log", [])][-24:]
    out["learner_counters"] = {k: int(getattr(lr, k, 0) or 0) for k in (                   # d180: supersede events
        "superseded", "surprise_supersedes", "recall_fixes", "rewrite_capped", "sup_extra", "floor_writes", "floor_auth",
        "topups", "topup_writes", "topup_capped", "topup_checks", "rel_writes", "iv_claims", "iv_changed", "iv_units", "early_demotes", "near_marks", "near_release_guarded", "untested_protects", "angular_tests", "release_refused", "committed_first_routes", "excess_reroutes", "commit_rekeys", "dup_freed", "split_room_recycles", "split_room_releases", "own_floored", "split_revisions", "superseded", "split_read_masks", "cotenant_splits", "ci_spares_freed", "ci_dups_merged", "ci_purity_tests", "ci_purity_splits", "pop_merges", "pop_merge_checks")}
    return out


def suite_similar14(build, seed, per_cue, rho=0.8):
    holder = {}

    def b(s):
        org, lr = build(s)
        holder["lr"] = lr
        return org, lr
    out = S13.suite_similar(b, seed, per_cue, rho=rho)
    lr = holder["lr"]
    out["id_checks"] = [list(x) for x in getattr(lr, "id_checks", [])][-200:]
    out["sep_checks"] = [list(x) for x in getattr(lr, "sep_checks", [])][-200:]
    out["superseded"] = int(getattr(lr, "superseded", 0) or 0)
    out["splits_made"] = int(getattr(lr, "splits_made", 0) or 0)
    out["split_routes"] = int(getattr(lr, "split_routes", 0) or 0)
    out["learner_extra"] = {k: int(getattr(lr, k, 0) or 0) for k in (
        "cusum_reopens", "superseded", "surprise_supersedes", "retired", "protos_retired", "released", "reengaged",
        "reconsolidated", "cons_near", "cons_kept", "demoted", "strong_changes", "merged", "iv_claims", "iv_changed", "iv_units", "early_demotes", "near_marks", "near_release_guarded", "untested_protects", "angular_tests", "release_refused", "committed_first_routes", "excess_reroutes", "commit_rekeys", "dup_freed", "split_room_recycles", "split_room_releases", "own_floored", "split_revisions", "superseded", "split_read_masks", "cotenant_splits", "ci_spares_freed", "ci_dups_merged", "ci_purity_tests", "ci_purity_splits", "pop_merges", "pop_merge_checks")}
    out["near_checks"] = [list(x) for x in getattr(lr, "near_checks", [])][-200:]
    return out


SUITES = {"composed": suite_composed, "capacity": suite_capacity, "similar14": suite_similar14}


def suite_pressure(build, seed, per_cue, n_new=16):
    """R3 UNDER CAPACITY PRESSURE, with a maintenance-disabled control that CAN fail. After A (6 cues), the organism learns
    n_new further cues (B; 6 + 16 = 22 > 16 registers), then save / terminate / FRESH-PROCESS restart, retest A and B.
    Two forks of the same trained-A state with identical streams: 'maint' (the learner's own maintenance on) and
    'nomaint' (lr.consol_replay = False: consolidated memories are no longer replayed or protected in sleep). Learners
    without consolidation ignore the flag (both forks identical). Controls: pre-learning checkpoint, memory reset."""
    world = make_bandit_world(seed, n_a=6, n_b=n_new)
    org, lr = build(seed)
    pre = (org.checkpoint_bytes(), pickle.dumps(lr, protocol=5))
    rng, rr = np.random.default_rng([seed, 7]), np.random.default_rng([seed, 8])
    kw = dict(n_a=6, n_b=n_new)
    out = {"n_new": n_new, "A_pre": _pooled_world(lr, org, world, "A")[0], "B_pre": _pooled_world(lr, org, world, "B")[0]}
    G.train(lr, org, world, world.cues("A"), per_cue, rng, rr, False)
    out["A_after_A"] = _pooled_world(lr, org, world, "A")[0]
    gain = out["A_after_A"] - out["A_pre"]
    trained = (org.checkpoint_bytes(), pickle.dumps(lr, protocol=5))
    for arm, maint in (("maint", True), ("nomaint", False)):
        o = ow.Organism.from_checkpoint(trained[0]); l = pickle.loads(trained[1])
        l.consol_replay = maint
        G.train(l, o, world, world.cues("B"), per_cue, np.random.default_rng([seed, 9]), np.random.default_rng([seed, 10]), False)
        r, _ = _step("eval", o, l, seed, per_cue, sets=["A", "B"], **kw)
        out[f"{arm}_A"], out[f"{arm}_B"] = r["A"], r["B"]
        out[f"{arm}_A_kept"] = (r["A"] - out["A_pre"]) / gain if gain > 0 else None
        out[f"{arm}_A_per_cue"] = r["A_per_cue"]
        out[f"{arm}_released"] = int(getattr(l, "released", 0) or 0)
        out[f"{arm}_consolidated"] = len(getattr(l, "consol", {}) or {})
        out[f"{arm}_pid"] = r["pid"]
    r, _ = _step("eval", ow.Organism.from_checkpoint(pre[0]), pickle.loads(pre[1]), seed, per_cue, sets=["A"], **kw)
    out["A_restart_prelearning_kept"] = (r["A"] - out["A_pre"]) / gain if gain > 0 else None
    org_r, lr_r = build(seed + 100000)
    out["A_memory_reset_kept"] = ((_pooled_world(lr_r, org_r, world, "A")[0] - out["A_pre"]) / gain) if gain > 0 else None
    return out


SUITES["pressure"] = suite_pressure

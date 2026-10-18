#!/usr/bin/env python3
"""d175: can the physical read's commit bit be a physical quantity?

The physical read (DI_KW_V4) lets only COMMITTED registers answer in its first read. The commit bit is controller state
(learner_v015 episode__*):
  - a success on an uncommitted register writes one EP contrast toward the taken action's code on the register's bonds
    (P-H, H-L, H-H); the commit_streak-th consecutive success (6) commits it, without a write;
  - a success on a committed register writes nothing (the write gate is closed);
  - a failure un-commits the register and DEPRESSES its output bonds (H-L and L-H scaled by 1 - rho = 0.5);
  - a revising register commits on its first success (with a write).
So a register's OUTPUT couplings (the H -> L block of C) carry its reward history physically. This probe measures, for
every carved register of every saved state, the output-coupling quantities a physical read could threshold, against the
commit bit and against whether the register's answer is right.
  out_sig  sigma_max of v = C[L, units] (16 x 2): the largest output current a unit-amplitude engaged register drives onto
           the output layer
  act      max over action codes a of |c_a^H v| / 4 (c_a = exp(i code_a), |c_a| = 4): the output current along the best
           action code, the decoder's direction; a_best its action, act2 the runner-up
  align    act / out_sig: the fraction of the register's output current along an action code
  obs      (chain worlds) the same along the consequence patterns o revealed by observation
  served   the cues for which the register is the most driven carved register (noise-free cue, all sites), with their drive
           and whether a_best is the cue's rule (right)
Modes (run from v09, PYTHONPATH=../v15):
  stats    the d166 captures (eval_capture/lean_<suite>_<seed>), the d166 end states (v015_states/d166_u3_lean) and the
           d172 chain states (v015_states/d172_chain), seeds 101-104; writes artifacts/dev/probe_d175_stats.json"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ["D158_CAPTURE"] = "0"
import json, pickle, sys, time  # noqa: E401,E402
import numpy as np  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
V09 = os.path.join(os.path.dirname(HERE), "v09")
sys.path[:0] = [V09, HERE]
import learner_v015 as LV  # noqa: E402,F401
import organism_w1 as ow  # noqa: E402
import gated_read as GR2  # noqa: E402

STATES = os.path.join(V09, "artifacts", "v015_states")
OUTD = os.path.join(V09, "artifacts", "dev")
SEEDS = (101, 102, 103, 104)
LIDX = np.arange(16, 32)


def features(org, lr, world, label):
    """One record per carved register (see the module docstring)."""
    regs = lr._regs(org)
    carved = np.asarray(lr.carved, bool)
    com = carved & np.asarray(lr.committed, bool)
    codes = np.exp(1j * np.asarray(world.action_codes))                     # (4, 16)
    outcomes = getattr(world, "outcome", None) or {}
    O = np.exp(1j * np.array([outcomes[c] for c in sorted(outcomes)])) if outcomes else None
    cues = sorted(world.rule)
    X = np.asarray(world.cue_codes)[cues]
    drv = GR2.register_drive(org, lr, X, np.ones(X.shape, bool))           # (n_cues, n_regs)
    drv_c = np.where(carved[None, :], drv, -np.inf)
    best = drv_c.argmax(1)
    rev = getattr(lr, "revising", None) or {}
    auth = getattr(lr, "authority", None) or set()
    rows = []
    for w in np.flatnonzero(carved):
        u = np.atleast_1d(regs[w])
        v = org.C[np.ix_(LIDX, u)]
        sig = float(np.linalg.svd(v, compute_uv=False)[0])
        a = np.linalg.norm(np.conj(codes) @ v, axis=1) / 4.0
        order = np.argsort(a)[::-1]
        served = [dict(cue=int(c), drive=round(float(drv[i, w]), 3), rule=int(world.rule[c]),
                       right=bool(int(order[0]) == int(world.rule[c])))
                  for i, c in enumerate(cues) if best[i] == w]
        rec = dict(state=label, w=int(w), com=bool(com[w]), streak=int(lr.streak[w]), n_acc=int(lr.n_acc[w]),
                   revising=bool(w in rev), auth=bool(w in auth), out_sig=round(sig, 4),
                   out_F=round(float(np.linalg.norm(v)), 4), act=round(float(a[order[0]]), 4),
                   act2=round(float(a[order[1]]), 4), a_best=int(order[0]), align=round(float(a[order[0]] / (sig + 1e-12)), 4),
                   served=served)
        if O is not None:
            rec["obs"] = round(float((np.linalg.norm(np.conj(O) @ v, axis=1) / 4.0).max()), 4)
        rows.append(rec)
    return rows


def auc(pos, neg):
    """P(score of a positive > score of a negative), ties counted half."""
    pos, neg = np.asarray(pos, float), np.asarray(neg, float)
    if not pos.size or not neg.size:
        return None
    gt = (pos[:, None] > neg[None, :]).mean()
    eq = (pos[:, None] == neg[None, :]).mean()
    return round(float(gt + 0.5 * eq), 4)


def stats():
    from probe_d163_read_attribution import suite_sets
    import gate_v013 as G13
    t0 = time.time()
    rows = []
    for suite in ("bandit", "pressure", "capacity", "similar14"):
        for seed in SEEDS:
            d = os.path.join(STATES, "eval_capture", f"lean_{suite}_{seed}")
            index = json.load(open(os.path.join(d, "index.json")))
            for e in index:
                blob = pickle.load(open(os.path.join(d, f"s{e['k']}.pkl"), "rb"))
                org, lr, world = ow.Organism.from_checkpoint(blob["org"]), pickle.loads(blob["lr"]), pickle.loads(blob["world"])
                rows += features(org, lr, world, f"cap_{suite}_{seed}_s{e['k']}")
    # composed end states are left out: probe_d163.suite_sets builds a world that does not match the composed suite's
    # (every read, the bit included, scores chance on it), so its action codes are the wrong reference
    for suite in ("G1", "G2", "chain"):
        for seed in SEEDS:
            d = pickle.load(open(os.path.join(STATES, "d166_u3_lean", f"NurseryV015U3_{suite}_{seed}.pkl"), "rb"))
            org, lr = ow.Organism.from_checkpoint(d["org"]), pickle.loads(d["lr"])
            world = G13.G.make_chain_world(seed) if suite == "chain" else suite_sets(suite, seed)[0]
            rows += features(org, lr, world, f"end_{suite}_{seed}")
    for seed in SEEDS:
        d = pickle.load(open(os.path.join(STATES, "d172_chain", f"NurseryV015U3_CHAIN_{seed}.pkl"), "rb"))
        org, lr = ow.Organism.from_checkpoint(d["org"]), pickle.loads(d["lr"])
        rows += features(org, lr, G13.G.make_chain_world(seed), f"chainA_{seed}")
    com = [r for r in rows if r["com"]]
    unc = [r for r in rows if not r["com"]]
    summ = {"n_committed": len(com), "n_uncommitted": len(unc), "auc_committed_vs_not": {}, "quantiles": {}}
    for f in ("out_sig", "out_F", "act", "align", "streak", "n_acc"):
        summ["auc_committed_vs_not"][f] = auc([r[f] for r in com], [r[f] for r in unc])
        summ["quantiles"][f] = {k: [round(float(np.quantile([r[f] for r in grp], q)), 4) for q in (0.05, 0.25, 0.5, 0.75, 0.95)]
                                for k, grp in (("committed", com), ("uncommitted", unc)) if grp}
    out = {"rows": rows, "summary": summ, "secs": round(time.time() - t0, 1)}
    os.makedirs(OUTD, exist_ok=True)
    dst = os.path.join(OUTD, "probe_d175_stats.json")
    json.dump(out, open(dst + ".tmp", "w"), indent=1)
    os.replace(dst + ".tmp", dst)
    print(json.dumps(summ, indent=1), out["secs"], flush=True)


ACT_SAT = 0.380        # stats: the committed registers' median act on the dev states (seeds 101-104; 0.381 without the
#                        mismatched composed end states, which the first stats run included); the act of an
#                        uncommitted register after k rewarded writes is 0.108 / 0.197 / 0.288 / 0.349 / 0.385 (k = 1..5)
ALIGN_MIN = 2 ** -0.5  # half the output power along the best action code (observation registers: align <= 0.47)
PHYS = {"hp": ACT_SAT * 2 ** -0.5,   # half the saturated output power; one failure (x 0.5 amplitude) falls below it
        "half": ACT_SAT * 0.5}       # half the saturated amplitude: a just-depressed committed register sits on it
DI_V4 = dict(theta=0.5, g=0.25, r=2.0, r_fam=2.0, margin=0.05, index=True, committed_only=True, excess_wta=0.05,
             reg_count="own", index_keys="phys", hop="q")


def phys_committed(org, lr, codes, act_min, align_min=ALIGN_MIN):
    """The physical commit state: a carved register whose output current along its best action code reaches act_min,
    with at least align_min of its output current along that code."""
    regs = lr._regs(org)
    carved = np.asarray(lr.carved, bool)
    c = np.exp(1j * np.asarray(codes))
    out = np.zeros(carved.size, bool)
    for w in np.flatnonzero(carved):
        v = org.C[np.ix_(LIDX, np.atleast_1d(regs[w]))]
        sig = np.linalg.svd(v, compute_uv=False)[0]
        act = (np.linalg.norm(np.conj(c) @ v, axis=1) / 4.0).max()
        out[w] = act >= act_min and act >= align_min * sig
    return out


def variant_lr(org, lr, codes, name):
    """The learner as the read sees it under a commit-state variant: 'bit' (the controller's commit bit), 'hp' / 'half'
    (phys_committed at PHYS[name]), '<p>_or_bit', '<p>_and_bit'."""
    import copy
    if name == "bit":
        return lr
    p, _, op = name.partition("_")
    ph = phys_committed(org, lr, codes, PHYS[p])
    bit = np.asarray(lr.carved, bool) & np.asarray(lr.committed, bool)
    lr2 = copy.copy(lr)
    lr2.committed = ph | bit if op == "or_bit" else (ph & bit if op == "and_bit" else ph)
    return lr2


VARIANTS = ("bit", "hp", "half", "hp_or_bit", "hp_and_bit")


def reads_capture(sub):
    """The capture suites (bandit R5, pressure, capacity, similar14) scored as probe_d158 scores them, per variant."""
    import probe_d158_capture_reads as P
    d = os.path.join(STATES, "eval_capture", sub)
    index = json.load(open(os.path.join(d, "index.json")))
    for e in index:
        e["rule"] = {int(c): a for c, a in e["rule"].items()}
    suite, seed = sub.rsplit("_", 1)
    suite = suite.split("_")[-1]
    todo = P.plan(suite, index)
    out = {"capture": sub, "suite": suite, "seed": int(seed), "reads": {}, "metrics": {}, "n_phys": {}}
    spec = dict(g=0.25, di={k: v for k, v in DI_V4.items() if k not in ("g", "r")})   # free_answers passes g and r = 2
    t0 = time.time()
    states = {}
    for k, _, _ in todo:
        if k not in states:
            blob = pickle.load(open(os.path.join(d, f"s{k}.pkl"), "rb"))
            states[k] = (ow.Organism.from_checkpoint(blob["org"]), pickle.loads(blob["lr"]), pickle.loads(blob["world"]))
    for name in VARIANTS:
        res, n_phys = {}, {}
        for k, which, keys in todo:
            org, lr, world = states[k]
            lr2 = variant_lr(org, lr, world.action_codes, name)
            n_phys[f"s{k}"] = int((np.asarray(lr2.carved, bool) & np.asarray(lr2.committed, bool)).sum())
            acc, per = P.score(org, lr2, world, which, keys, spec)
            res[f"s{k}_{which}"] = {"acc": round(acc, 4), "per": {c: round(v, 4) for c, v in per.items()}}
        out["reads"][name], out["n_phys"][name] = res, n_phys
        out["metrics"][name] = P.metrics(suite, index, res)
        print(json.dumps({"read": name, **out["metrics"][name]}, default=float), flush=True)
    out["secs"] = round(time.time() - t0, 1)
    dst = os.path.join(OUTD, f"probe_d175_reads_{sub}.json")
    json.dump(out, open(dst + ".tmp", "w"), indent=1, default=float)
    os.replace(dst + ".tmp", dst)


def reads_end(suite, seed):
    """End states: chain (the d172 CHAIN states, on the suite's own x / o presentations) or G1, G2 (the d166 end states,
    probe_d167's presentations), per variant. (composed is not valid here: suite_sets' composed world does not match the
    suite's, every read scores chance.)"""
    import gate_v013 as G13
    G = G13.G
    out = {"suite": suite, "seed": seed, "acc": {}, "branches": {}}
    if suite == "chain":
        d = pickle.load(open(os.path.join(STATES, "d172_chain", f"NurseryV015U3_CHAIN_{seed}.pkl"), "rb"))
        world = G.make_chain_world(seed)
        sets = {}
        for which, key in (("x", 0), ("o", 1)):
            rng = np.random.default_rng([G.EVAL_SEED, key])
            C, M, T = [], [], []
            for c in world.cues(which):
                x, m = world.present(c, rng, G.EVAL_REPS)
                C.append(x); M.append(m); T += [world.rule[c]] * G.EVAL_REPS
            sets[which] = (np.concatenate(C), np.concatenate(M), np.array(T))
    else:
        from probe_d163_read_attribution import suite_sets
        d = pickle.load(open(os.path.join(STATES, "d166_u3_lean", f"NurseryV015U3_{suite}_{seed}.pkl"), "rb"))
        world, cue_sets = suite_sets(suite, seed)
        sets = {}
        for name, cues in cue_sets.items():
            rng = np.random.default_rng([seed, 1520, len(name)])
            C, M, T = [], [], []
            for c in cues:
                x, m = world.present(c, rng, 8)
                C.append(x); M.append(m); T += [world.rule[c]] * 8
            sets[name] = (np.concatenate(C), np.concatenate(M), np.array(T))
    org, lr = ow.Organism.from_checkpoint(d["org"]), pickle.loads(d["lr"])
    for name in VARIANTS:
        lr2 = variant_lr(org, lr, world.action_codes, name)
        for sname, (C, M, T) in sets.items():
            a, br = GR2.drive_index_read(org, lr2, C, M, world.action_codes, np.random.default_rng([seed, 1752]), **DI_V4)
            out["acc"].setdefault(sname, {})[name] = round(float((np.asarray(a) == T).mean()), 4)
            out["branches"].setdefault(sname, {})[name] = {k: round(v, 3) for k, v in br.items()}
    print(json.dumps(out["acc"]), flush=True)
    dst = os.path.join(OUTD, f"probe_d175_reads_end_{suite}_{seed}.json")
    json.dump(out, open(dst + ".tmp", "w"), indent=1)
    os.replace(dst + ".tmp", dst)


if __name__ == "__main__":
    if sys.argv[1] == "stats":
        stats()
    elif sys.argv[1] == "reads":
        reads_capture(sys.argv[2])
    elif sys.argv[1] == "reads_end":
        reads_end(sys.argv[2], int(sys.argv[3]))

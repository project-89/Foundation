#!/usr/bin/env python3
"""D119 probe: WHY do A cues lose their memory on similar14 (near-copies S trained after A)?

Runs the similar14 suite once and, in this process only:
- after every training episode, diffs the learner's register state (carved, committed, mem_action, owner) and the
  mechanism counters, and logs every change that touches a register that ever served an A cue, with the cue presented;
- at the end, for each A cue, presents fresh observations and records the read path: the nearest carved register by
  key match (owner, committed, authority, its action), the best consolidated memory (match, action, excess), and the
  learner's answer vs the rule.
argv: CLASS_SPEC SEED [PER_CUE]   (PYTHONPATH must include v15)"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json, sys  # noqa: E401,E402
import numpy as np  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import run_v014_dev as R  # noqa: E402
import suites_v013 as S13  # noqa: E402

spec, seed = sys.argv[1], int(sys.argv[2])
per_cue = int(sys.argv[3]) if len(sys.argv) > 3 else 96
Cls = R.load_class(spec)
world, _ = S13.similar_world(seed, 0.8)
A, S = world.cues("A"), world.cues("S")
COUNTERS = ("released", "retired", "merged", "recycled", "splits_made", "split_routes", "superseded", "surprise_supersedes",
            "cusum_reopens", "protos_retired", "reconsolidated", "cons_near", "refused_evict", "consol_hits", "reengaged",
            "recon_registers", "misroute_defers", "protected_failures", "identity_reopens", "other_success_grants",
            "demoted", "strong_changes", "cons_kept", "merged", "near_release_guarded", "release_refused", "undecided_splits")
EV, A_REGS = [], {}
orig_episode = Cls.episode


def snap(lr):
    if lr.committed is None:
        return None
    return {"carved": lr.carved.copy(), "committed": lr.committed.copy(), "mem": dict(getattr(lr, "mem_action", {})),
            "owner": dict(getattr(lr, "owner", {})), "auth": set(getattr(lr, "authority", set())),
            "cnt": {k: int(getattr(lr, k, 0) or 0) for k in COUNTERS}, "consol": {k: int(d["action"]) for k, d in (getattr(lr, "consol", {}) or {}).items()}}


def episode(self, org, cue_idx, cue, mask, world_, reward_fn):
    s0 = snap(self)
    a, r = orig_episode(self, org, cue_idx, cue, mask, world_, reward_fn)
    s1 = snap(self)
    if s1 is not None:
        for w, c in s1["owner"].items():
            if c in A:
                A_REGS.setdefault(int(w), set()).add(int(c))
        if s0 is not None:
            touched = []
            for w in A_REGS:
                ch = {}
                for key in ("carved", "committed"):
                    if bool(s0[key][w]) != bool(s1[key][w]):
                        ch[key] = f"{int(s0[key][w])}->{int(s1[key][w])}"
                if s0["mem"].get(w) != s1["mem"].get(w):
                    ch["mem"] = f"{s0['mem'].get(w)}->{s1['mem'].get(w)}"
                if s0["owner"].get(w) != s1["owner"].get(w):
                    ch["owner"] = f"{s0['owner'].get(w)}->{s1['owner'].get(w)}"
                if (w in s0["auth"]) != (w in s1["auth"]):
                    ch["auth"] = f"{int(w in s0['auth'])}->{int(w in s1['auth'])}"
                if ch:
                    touched.append({"w": w, "A_cues": sorted(A_REGS[w]), **ch})
            dc = {k: s1["cnt"][k] - s0["cnt"][k] for k in COUNTERS if s1["cnt"][k] != s0["cnt"][k]}
            cons_ch = {"consol_added": sorted(set(s1["consol"]) - set(s0["consol"])), "consol_removed": sorted(set(s0["consol"]) - set(s1["consol"]))}
            cons_ch = {k: v for k, v in cons_ch.items() if v}
            if touched or cons_ch:
                EV.append({"t": int(self.clock), "cue": int(cue_idx), "set": "A" if cue_idx in A else "S", "a": int(a), "r": int(r),
                           "w": int(getattr(self, "_last_w", -1)), "touched": touched, "counters": dc, **cons_ch})
    return a, r


Cls.episode = episode
holder = {}
build = R.make_build(spec)


def b(s):
    org, lr = build(s)
    holder["lr"], holder["org"] = lr, org
    return org, lr


res = R.S14.SUITES["similar14"](b, seed, per_cue)
lr, org = holder["lr"], holder["org"]
regs = lr._regs(org)
rng = np.random.default_rng([seed, 4242])
read = {}
for c in A:
    rows = []
    for _ in range(6):
        cue, mask = world.present(c, rng, 1)
        carved = np.flatnonzero(lr.carved)
        km = [lr.key_match(org, cue, mask, regs[w]) for w in carved]
        w = int(carved[int(np.argmax(km))]) if carved.size else -1
        mc, k = lr._consol_best(cue, mask) if getattr(lr, "consol", None) else (0.0, None)
        ans = int(lr.respond(org, c, cue, mask, world, reps=1, rng=np.random.default_rng(int(rng.integers(2 ** 31))))[0])
        rows.append({"w": w, "km": round(float(max(km)) if km else 0.0, 3), "w_owner": lr.owner.get(w),
                     "w_committed": bool(lr.committed[w]) if w >= 0 else None, "w_auth": w in getattr(lr, "authority", set()),
                     "w_action": getattr(lr, "mem_action", {}).get(w), "consol": k, "m_c": round(float(mc), 3),
                     "consol_action": (lr.consol[k]["action"] if k is not None else None), "answer": ans, "rule": int(world.rule[c])})
    read[int(c)] = {"acc": float(np.mean([x["answer"] == x["rule"] for x in rows])), "rows": rows}
print(json.dumps({"A_cue_drops": res["A_cue_drops"], "A_after_S": res["A_after_S"], "S_after_S": res["S_after_S"]}))
print(json.dumps({"A_regs": {w: sorted(v) for w, v in A_REGS.items()}}))
for e in EV:
    print(json.dumps(e, default=int))
for c, v in read.items():
    print(json.dumps({"read_A": c, **v}, default=int))

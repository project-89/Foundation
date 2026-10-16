#!/usr/bin/env python3
"""Record step snapshots of the legacy dev candidate (learners_v014_dev.V014q3k) for the flattening equivalence test.

Runs one of the real dev suites (bandit with R5 revision, similar14, capacity) at a reduced size. Every top-level
call of episode / sleep / respond (sampled for respond) is snapshotted BEFORE and AFTER:
  (kind, args, learner state, organism) -> (return value, learner state, organism)
so a flattened learner can be replayed against each step from the identical state (replay_flat.py).
Reward functions are stored as their four outcomes (W1's reward is deterministic: action == rule).
argv: SUITE (bandit|similar14|capacity) SEED PER_CUE OUTDIR [RESPOND_EVERY (default 25)]"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import copy, gzip, json, pickle, sys, time  # noqa: E401,E402
import numpy as np  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
V09 = os.path.join(os.path.dirname(os.path.dirname(HERE)), "v09")
sys.path.insert(0, V09)
import run_v014_dev as R  # noqa: E402
import gate_v013 as G13  # noqa: E402


def state_of(lr):
    d = dict(lr.__dict__)
    for k in ("_org_ref", "episode", "sleep", "respond"):
        d.pop(k, None)
    return copy.deepcopy(d)


def main():
    suite, seed, per_cue, outdir = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    every = int(sys.argv[5]) if len(sys.argv) > 5 else 25
    os.makedirs(outdir, exist_ok=True)
    spec = "learners_v014_dev:V014q3k"
    counters = {"episode": 0, "sleep": 0, "respond": 0, "respond_seen": 0}
    depth = [0]
    t0 = time.time()

    def wrap(lr, kind):
        orig = getattr(type(lr), kind).__get__(lr, type(lr))

        def f(org, *args, **kw):
            if depth[0] > 0:
                return orig(org, *args, **kw)
            take = True
            if kind == "respond":
                counters["respond_seen"] += 1
                take = counters["respond_seen"] % every == 1
            if not take:
                depth[0] += 1
                try:
                    return orig(org, *args, **kw)
                finally:
                    depth[0] -= 1
            a2 = list(args)
            if kind == "episode":                                  # (cue_idx, cue, mask, world, reward_fn)
                rf = a2[4]
                a2[4] = [bool(rf(a)) for a in range(len(a2[3].action_codes))]
            pre = {"kind": kind, "args": copy.deepcopy(a2), "kw": copy.deepcopy(kw), "lr": state_of(lr),
                   "org": copy.deepcopy(org), "cls": type(lr).__name__}
            depth[0] += 1
            try:
                ret = orig(org, *args, **kw)
            finally:
                depth[0] -= 1
            post = {"ret": copy.deepcopy(ret), "lr": state_of(lr), "org": copy.deepcopy(org)}
            n = counters[kind]; counters[kind] += 1
            with gzip.open(os.path.join(outdir, f"{kind}_{n:05d}.pkl.gz"), "wb", compresslevel=3) as fh:
                pickle.dump({"pre": pre, "post": post}, fh, protocol=pickle.HIGHEST_PROTOCOL)
            return ret
        return f

    base_build = R.make_build(spec)

    def build(s):
        org, lr = base_build(s)
        for kind in ("episode", "sleep", "respond"):
            setattr(lr, kind, wrap(lr, kind))
        return org, lr

    if suite == "bandit":
        arm = R.arm_for(spec)
        _orig = G13.build

        def build_arm(a, role, s, tag):
            org, lr = _orig(a, role, s, tag)
            for kind in ("episode", "sleep", "respond"):
                setattr(lr, kind, wrap(lr, kind))
            return org, lr
        G13.G.build = build_arm
        G13.GV.build = build_arm
        res = G13.G11.suite_bandit(arm, "native", seed, per_cue)
    else:
        res = R.S14.SUITES[suite](build, seed, per_cue)
    meta = {"suite": suite, "seed": seed, "per_cue": per_cue, "counters": counters, "secs": round(time.time() - t0, 1),
            "result_scalars": {k: v for k, v in (res or {}).items() if isinstance(v, (int, float))}}
    json.dump(meta, open(os.path.join(outdir, "meta.json"), "w"), indent=1)
    print(json.dumps({"done": outdir, **meta}), flush=True)


if __name__ == "__main__":
    main()

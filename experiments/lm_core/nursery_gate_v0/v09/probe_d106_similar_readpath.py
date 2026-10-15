#!/usr/bin/env python3
"""D106 (v0.14 dev): WHERE is A lost under similar cues? Re-runs suites_v013.suite_similar (rho = 0.8) for the named
learner class exactly as run_v014_dev does (deterministic: same builder, world and streams), then scores A three ways:
  full            the organism's own read path (respond: T arbitration + FAMILIAR_READ + authority registers)
  slow_only       every register ablated: what the slow store T alone answers
  registers_only  T replaced by its pre-training value: what the fast registers alone answer
and lists every committed register (its nearest A/S cue by centroid, remembered action, authority, splits).
If registers_only keeps A but full does not, the read path picks the wrong system; if registers_only loses A too, the A
memories themselves were overwritten, released or misrouted.
argv: CLASS_SPEC SEED [PER_CUE]"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json, sys  # noqa: E401,E402
import numpy as np  # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import run_v014_dev as R  # noqa: E402
import suites_v012 as S12  # noqa: E402
import suites_v013 as S13  # noqa: E402
import suites_v014 as S14  # noqa: E402


def main():
    spec, seed = sys.argv[1], int(sys.argv[2])
    per_cue = int(sys.argv[3]) if len(sys.argv) > 3 else 96
    build0 = R.make_build(spec)
    hold = {}

    def b(s):
        org, lr = build0(s)
        hold["org"], hold["lr"] = org, lr
        hold["T0"] = None if org.T is None else org.T.copy()
        tr = getattr(lr, "T_rule", None)
        hold["Tr0"] = None if tr is None else np.array(tr, copy=True)
        return org, lr
    res = S13.suite_similar(b, seed, per_cue, rho=0.8)
    org, lr = hold["org"], hold["lr"]
    world, _ = S13.similar_world(seed, 0.8)
    full, full_per = S14._pooled_world(lr, org, world, "A")
    lr_s, org_s = S12._ablated(lr, org, list(range(len(lr.carved))), False, hold["T0"], hold["Tr0"])
    slow, slow_per = S14._pooled_world(lr_s, org_s, world, "A")
    lr_r, org_r = S12._ablated(lr, org, [], True, hold["T0"], hold["Tr0"])
    regs, regs_per = S14._pooled_world(lr_r, org_r, world, "A")
    A = world.cues("A"); S = world.sets["S"]
    codes = {int(c): np.exp(1j * world.cue_codes[c]) / np.sqrt(len(world.cue_codes[c])) for c in list(A) + list(S)}
    own = getattr(lr, "own_list", {}) or {}
    rows = []
    for w in np.flatnonzero(lr.carved & lr.committed):
        w = int(w); L_ = own.get(w)
        near = None
        if L_:
            c = np.sum(L_, axis=0); c = c / max(np.linalg.norm(c), 1e-12)
            near = max(codes, key=lambda q: abs(np.vdot(codes[q], c)))
            near = ("A" if near in set(int(a) for a in A) else "S") + str(near)
        rows.append({"reg": w, "nearest_cue": near, "action": getattr(lr, "mem_action", {}).get(w),
                     "authority": w in getattr(lr, "authority", set()), "splits": len(getattr(lr, "splits", {}).get(w, []) or [])})
    truth = {("A" + str(int(c))): int(world.rule[c]) for c in A}
    truth.update({("S" + str(int(c))): int(world.rule[c]) for c in S})
    out = {"spec": spec, "seed": seed, "suite": {k: v for k, v in res.items() if not isinstance(v, (list, dict))},
           "A_full": full, "A_slow_only": slow, "A_registers_only": regs,
           "A_full_per_cue": full_per, "A_slow_per_cue": slow_per, "A_regs_per_cue": regs_per,
           "committed": rows, "truth": truth,
           "counters": {k: int(getattr(lr, k, 0) or 0) for k in ("released", "refused_evict", "recycled", "consol_hits",
                                                                  "splits_made", "split_routes", "superseded", "misroute_defers")},
           "n_consolidated": len(getattr(lr, "consol", {}) or {})}
    path = os.path.join(HERE, "artifacts", "dev", f"probe_d106_{spec.split(':')[1]}_{seed}.json")
    json.dump(out, open(path + ".tmp", "w"), indent=1, default=float); os.replace(path + ".tmp", path)
    print(json.dumps({"done": path, "A_full": full, "A_slow_only": slow, "A_registers_only": regs}))


if __name__ == "__main__":
    main()

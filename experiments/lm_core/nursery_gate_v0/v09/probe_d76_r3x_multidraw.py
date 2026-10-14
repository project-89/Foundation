#!/usr/bin/env python3
"""D76: R3 under interference over MANY distractor draws (v0.12 Review P2-2). Train A once per (class, seed); then for
each distractor key k, from a copy of the trained state: suites_v012-style distraction (per_cue x |A| novel random masked
patterns, random 25% reward, plasticity on; rng [seed, k]) + 3 sleeps; A pooled over 5 evaluation draws, in-process.
Reports gain kept per draw, dense-sleep acceptances, and theta_fam. usage: OUT CLASSES SEEDS KEYS"""
import copy, json, os, sys, time
import multiprocessing as mp
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(v, "1")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import gate_v092 as GR  # noqa: E402
import suites_v012 as S  # noqa: E402
import organism_w1 as ow  # noqa: E402
from world1 import make_bandit_world  # noqa: E402
G = GR.G


def cls_of(name):
    for m in ("learners_v013_dev", "learners_v012_dev"):
        mod = __import__(m)
        if hasattr(mod, name):
            return getattr(mod, name)
    raise KeyError(name)


def job(a):
    name, seed, keys = a; t0 = time.time()
    C = cls_of(name)
    org, lr0 = GR.build(GR.CAND, "native", seed, 80)
    lr = C.__new__(C); lr._org_ref = None; lr.__dict__.update(lr0.__dict__)
    world = make_bandit_world(seed)
    rng, rr = np.random.default_rng([seed, 7]), np.random.default_rng([seed, 8])
    A_pre = S._pooled_acc(lr, org, world, "A")
    G.train(lr, org, world, world.cues("A"), G.CFG["per_cue"], rng, rr, False)
    A_after = S._pooled_acc(lr, org, world, "A")
    gain = A_after - A_pre
    blob = (org.checkpoint_bytes(), copy.deepcopy(lr))
    k_mask = int(round(world.mask_frac * 16)); n_d = G.CFG["per_cue"] * len(world.cues("A"))
    draws = {}
    for k in keys:
        o = ow.Organism.from_checkpoint(blob[0]); l = copy.deepcopy(blob[1])
        if hasattr(l, "_org_ref"):
            l._org_ref = None
        drng = np.random.default_rng([seed, k])
        for _ in range(n_d):
            cue = drng.uniform(-np.pi, np.pi, size=(1, 16)); mask = np.ones((1, 16), bool); mask[0, drng.choice(16, k_mask, replace=False)] = False
            l.episode(o, -1, cue, mask, world, lambda a_: bool(drng.random() < 0.25))
        A_nomaint = S._pooled_acc(l, o, world, "A")
        n_log = len(l.sleep_log); fam0 = float(getattr(l, "theta_fam", np.inf))
        for _ in range(3):
            l.sleep(o, world)
        A_k = S._pooled_acc(l, o, world, "A")
        draws[k] = {"kept": (A_k - A_pre) / gain if gain > 0 else None, "kept_nomaint": (A_nomaint - A_pre) / gain if gain > 0 else None,
                    "dense_accepted": [bool(s[0]) for s in l.sleep_log[n_log:]], "theta_fam": [round(fam0, 3), round(float(getattr(l, "theta_fam", np.inf)), 3)],
                    "validation": getattr(l, "sleep_validation", [])[-6:]}
    ks = [d["kept"] for d in draws.values()]
    return {"cls": name, "seed": seed, "secs": round(time.time() - t0, 1), "A_pre": A_pre, "A_after_A": A_after,
            "kept_min": min(ks), "kept_mean": float(np.mean(ks)), "draws": draws}


if __name__ == "__main__":
    out = sys.argv[1]; names = sys.argv[2].split(","); seeds = [int(x) for x in sys.argv[3].split(",") if x]
    keys = [int(x) for x in sys.argv[4].split(",") if x]
    rows = []
    with mp.get_context("spawn").Pool(8) as pool:
        for r in pool.imap_unordered(job, [(n, s, keys) for s in seeds for n in names]):
            rows.append(r); print(json.dumps({"done": f"{r['cls']}/{r['seed']}", "kept_min": round(r["kept_min"], 3), "kept_mean": round(r["kept_mean"], 3), "secs": r["secs"]}), flush=True)
            json.dump(rows, open(out, "w"), indent=1, default=float)

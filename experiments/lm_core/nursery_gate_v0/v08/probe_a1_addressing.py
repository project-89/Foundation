#!/usr/bin/env python3
"""v0.8 dev probe A1 (dev seeds 101-108 only): addressing separability at the cue level.

Proxy: a register's key is the clean phasor of the cue that carved it (the CRM running-mean key converges to that
direction). A presentation is the world's noisy, masked cue (von Mises kappa 4, 1/3 masked). key_match = |<u, key>| /
(|u| |key|), as in learners_w1.key_match.
  plain keys (v0.7)      : key_c = clean cue c
  protected keys (v0.8)  : carve in presentation order; key_c = clean cue c minus its projection onto the span of the
                           keys already carved (complex Gram-Schmidt; ProtectedInnovationUpdate.protectedInnovation)
For the bandit's 12 cues (A then B) and the 24-cue ladder pool, measure the self-match (a presentation of c against
key_c) and the best cross-match (against the best other key), and the rates, over thresholds, of
  collision  : best cross-match >= theta (and above self) -> the cue would be read from a wrong register
  false-novel: self-match < theta -> a familiar cue would carve a new register
"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from world1 import make_bandit_world  # noqa: E402

DEV_SEEDS = list(range(101, 109))
REPS = 200


def phasor(code, mask=None):
    u = np.exp(1j * code)
    return u if mask is None else np.where(mask, u, 0.0)


def protect(keys):
    out = []
    for k in keys:
        v = k.astype(complex).copy()
        for q in out:
            v = v - np.vdot(q, v) * q
        n = np.linalg.norm(v)
        out.append(v / n if n > 1e-9 else v)
    return np.array(out)


def match(u, K):
    return np.abs(K.conj() @ u) / (np.linalg.norm(K, axis=1) * np.linalg.norm(u) + 1e-12)


def study(cue_ids, world, rng, kind):
    clean = np.array([phasor(world.cue_codes[c]) for c in cue_ids])
    K = clean / np.linalg.norm(clean, axis=1, keepdims=True) if kind == "plain" else protect(clean / 4.0)
    selfm, crossm = [], []
    for i, c in enumerate(cue_ids):
        noisy, mask = world.present(c, rng, n=REPS)
        for r in range(REPS):
            m = match(phasor(noisy[r], mask[r]), K)
            selfm.append(m[i]); crossm.append(np.max(np.delete(m, i)))
    return np.array(selfm), np.array(crossm)


def rates(selfm, crossm, th):
    collision = np.mean((crossm >= th) & (crossm > selfm))
    wrong_best = np.mean(crossm > selfm)          # threshold-free: the best-matching key is someone else's
    false_novel = np.mean(selfm < th)
    return collision, wrong_best, false_novel


out = {}
for setname, ids in (("bandit12", None), ("ladder24", None)):
    for kind in ("plain", "protected"):
        S, X = [], []
        per_seed = {}
        for s in DEV_SEEDS:
            w = make_bandit_world(s)
            cue_ids = w.cues("A") + w.cues("B") if setname == "bandit12" else w.cues("A24")
            sm, xm = study(cue_ids, w, np.random.default_rng([808, s]), kind)
            S.append(sm); X.append(xm)
            per_seed[s] = {"max_cross": round(float(xm.max()), 3), "p99_cross": round(float(np.quantile(xm, 0.99)), 3),
                           "p01_self": round(float(np.quantile(sm, 0.01)), 3), "wrong_best": round(float(np.mean(xm > sm)), 4)}
        S, X = np.concatenate(S), np.concatenate(X)
        grid = {}
        for th in (0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6):
            c, wb, fn = rates(S, X, th)
            grid[th] = (round(float(c), 4), round(float(fn), 4))
        out[f"{setname}/{kind}"] = {"per_seed": per_seed, "grid(theta)->(collision, false_novel)": grid,
                                    "self_mean": round(float(S.mean()), 3), "cross_mean": round(float(X.mean()), 3),
                                    "wrong_best_pooled": round(float(np.mean(X > S)), 4)}
        print(f"\n== {setname} / {kind}: self-match mean {S.mean():.3f} (p01 {np.quantile(S,0.01):.3f}); best cross-match mean {X.mean():.3f} (p99 {np.quantile(X,0.99):.3f}, max {X.max():.3f}); best key is wrong in {np.mean(X>S):.4f} of presentations")
        print("   theta: (collision, false-novel) ->", grid)
        print("   per seed max cross-match:", {s: v["max_cross"] for s, v in per_seed.items()})
json.dump(out, open(os.path.join(HERE, "artifacts", "dev", "probe_a1_addressing.json"), "w"), indent=1)

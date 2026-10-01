#!/usr/bin/env python3
"""v0.9 dev probe D1 (dev seeds 101-108): does a dentate-gyrus-like sparse expansion of the RAW masked cue lower the
single-presentation addressing error floor that v0.8 found (A2/A6)?  Same decision model as probe_a2_novelty.py:
FAMILIAR = cue already carved (keys = all cues of the set): correct iff argmax is the cue and match >= theta; NOVEL =
cue not carved (keys = all other cues): correct iff max match < theta. Errors: false-familiar, false-novel, misroute;
reported at the theta minimising their sum. Keys are the clean-cue code (the CRM-key proxy A2 used).
Codes: raw16 = the masked phasor u (A2, reproduced as the baseline); dg(M, k) = k-winners-take-all on |E u| with phase
arg(E u), E a fixed complex Gaussian M x 16 matrix (seed-independent of the world), match = |s_key^H s| / norms.
DG-FAILS-INFO-ABSENT (062cd398) is respected: the expansion acts on the raw observed cue."""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from world1 import make_bandit_world  # noqa: E402
DEV_SEEDS = list(range(101, 109)); REPS = 100
ph = lambda code, mask: np.where(mask, np.exp(1j * code), 0.0)
THETAS = np.round(np.arange(0.05, 0.96, 0.025), 3)


def dg(U, E, k):
    H = U @ E.T
    if k >= E.shape[0]:
        return np.exp(1j * np.angle(H)) * (np.abs(H) > 0)
    S = np.zeros_like(H)
    idx = np.argpartition(np.abs(H), -k, axis=1)[:, -k:]
    rows = np.arange(H.shape[0])[:, None]
    S[rows, idx] = np.exp(1j * np.angle(H[rows, idx]))
    return S


def match(X, K):
    return np.abs(X.conj() @ K.T) / (np.linalg.norm(X, axis=1)[:, None] * np.linalg.norm(K, axis=1)[None, :] + 1e-12)


def run(code_fn, setname, n):
    fb, fs, nm = [], [], []
    for s in DEV_SEEDS:
        w = make_bandit_world(s); rng = np.random.default_rng([919, s, n])
        ids = w.cues("A") + w.cues("B") if setname == "bandit12" else w.cues("A24")
        K = code_fn(np.array([np.exp(1j * w.cue_codes[c]) for c in ids]))
        for i, c in enumerate(ids):
            U = []
            for _ in range(REPS):
                noisy, mask = w.present(c, rng, n=n)
                U.append(np.mean([ph(noisy[j], mask[j]) for j in range(n)], axis=0))
            m = match(code_fn(np.array(U)), K)
            fb += list(m.max(1)); fs += list(np.argmax(m, 1) == i); nm += list(np.delete(m, i, axis=1).max(1))
    fb, fs, nm = map(np.array, (fb, fs, nm))
    tot = [(np.mean(nm >= t) + np.mean(fb < t) + np.mean((fb >= t) & ~fs), t) for t in THETAS]
    best, th = min(tot)
    return {"best_total_error": round(float(best), 4), "theta": float(th),
            "false_familiar": round(float(np.mean(nm >= th)), 4), "false_novel": round(float(np.mean(fb < th)), 4),
            "misroute": round(float(np.mean((fb >= th) & ~fs)), 4), "misroute_any_theta": round(float(np.mean(~fs)), 4)}


if __name__ == "__main__":
    res = {}
    codes = {"raw16": lambda U: U}
    for M in (64, 128, 256, 512):
        E = (np.random.default_rng([4242, M]).standard_normal((M, 16)) + 1j * np.random.default_rng([4243, M]).standard_normal((M, 16))) / np.sqrt(32)
        for frac in (1 / 32, 1 / 16, 1 / 8, 1 / 4, 1.0):
            k = max(2, int(round(M * frac)))
            codes[f"dg{M}_k{k}"] = (lambda E, k: (lambda U: dg(U, E, k)))(E, k)
    for setname in ("bandit12", "ladder24"):
        for n in (1, 2):
            for name, fn in codes.items():
                r = run(fn, setname, n); res[f"{setname}/n{n}/{name}"] = r
                print(f"{setname} n={n} {name:12s} total {r['best_total_error']:.4f} @theta {r['theta']:.3f} (FF {r['false_familiar']:.3f} FN {r['false_novel']:.3f} MR {r['misroute']:.3f}; argmax-wrong {r['misroute_any_theta']:.3f})", flush=True)
    json.dump(res, open(os.path.join(HERE, "artifacts", "dev", "probe_d1_dg_addressing.json"), "w"), indent=1)

#!/usr/bin/env python3
"""v0.9 dev probe D1b: D1's addressing model on the FACTOR-suite cues (16 combinations of 4x4 factor values; f1 on sites
0-7, f2 on sites 8-15, so combinations sharing a factor share half their sites). Same codes and error definitions as
probe_d1_dg_addressing.py; keys = clean codes of all 16 combinations."""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE)
from world1 import make_factor_world  # noqa: E402
import probe_d1_dg_addressing as d1  # noqa: E402


def run(code_fn, n):
    fb, fs, nm = [], [], []
    for s in d1.DEV_SEEDS:
        w = make_factor_world(s, "G1"); rng = np.random.default_rng([929, s, n])
        ids = list(range(w.cue_codes.shape[0]))
        K = code_fn(np.array([np.exp(1j * w.cue_codes[c]) for c in ids]))
        for i, c in enumerate(ids):
            U = []
            for _ in range(d1.REPS):
                noisy, mask = w.present(c, rng, n=n)
                U.append(np.mean([d1.ph(noisy[j], mask[j]) for j in range(n)], axis=0))
            m = d1.match(code_fn(np.array(U)), K)
            fb += list(m.max(1)); fs += list(np.argmax(m, 1) == i); nm += list(np.delete(m, i, axis=1).max(1))
    fb, fs, nm = map(np.array, (fb, fs, nm))
    best, th = min((np.mean(nm >= t) + np.mean(fb < t) + np.mean((fb >= t) & ~fs), t) for t in d1.THETAS)
    return round(float(best), 4), float(th), round(float(np.mean(~fs)), 4)


if __name__ == "__main__":
    out = {}
    for n in (1, 2):
        for M, frac in [(None, None), (128, 1 / 4), (256, 1 / 8), (256, 1 / 4), (512, 1 / 8), (512, 1 / 4), (1024, 1 / 8)]:
            if M is None:
                name, fn = "raw16", (lambda U: U)
            else:
                k = int(M * frac)
                E = (np.random.default_rng([4242, M]).standard_normal((M, 16)) + 1j * np.random.default_rng([4243, M]).standard_normal((M, 16))) / np.sqrt(32)
                name, fn = f"dg{M}_k{k}", (lambda E, k: (lambda U: d1.dg(U, E, k)))(E, k)
            r = run(fn, n); out[f"n{n}/{name}"] = r
            print(f"factor16 n={n} {name:11s} total {r[0]:.4f} @theta {r[1]:.3f}  argmax-wrong {r[2]:.4f}", flush=True)
    json.dump(out, open(os.path.join(HERE, "artifacts", "dev", "probe_d1b_factor.json"), "w"), indent=1)

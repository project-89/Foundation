#!/usr/bin/env python3
"""C2 (dev): implant the feature-space Hebbian / least-squares organ T (law_c1) into a REAL W1 organism and measure
organ-only accuracy through the actual settle (registers quenched, as D9's organ_only). Fresh body (couplings at
initialization), the same cues and noise. Two magnitude scalings: 'max' (largest |T_ijk| = t_cap) and 'sat'
(scaled so the median |T_ijk| = t_cap, then projected entrywise to the cap, as project_T does in training).
If implanted T reaches ~0.9 at 24 cues the organ's DYNAMICS can express it and the ceiling is the LEARNING RULE; if
it stays ~0.45 the dynamics are the bottleneck."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import law_c1_organ_capacity as C1  # noqa: E402
import probe_d6_churn as D6  # noqa: E402
import probe_d9_organ as D9  # noqa: E402
from organism_w1 import project_T  # noqa: E402
P = D6.P


def implant(seed, M, rng):
    world = P.G.make_bandit_world(seed, n_a=M)
    cues = world.cues("A"); codes = world.action_codes
    Xtr, ytr = C1.feats(world, cues, rng, C1.TRAIN_PER_CUE)
    Y = np.exp(1j * codes[ytr])
    T_ls = np.linalg.solve(Xtr.conj().T @ Xtr + np.eye(120), Xtr.conj().T @ Y).T
    cue_of = np.repeat(cues, C1.TRAIN_PER_CUE)
    T_hb = sum(np.exp(1j * codes[world.rule[c]])[:, None] * np.conj(Xtr[cue_of == c].mean(0))[None, :] for c in cues)
    out = {}
    for name, T in (("LS", T_ls), ("HEBB", T_hb)):
        for sc in ("max", "sat"):
            org, lr = D6.make_build("none")("d6-none", "native", seed, M)
            Ts = T * (C1.T_CAP / np.abs(T).max() if sc == "max" else C1.T_CAP / np.median(np.abs(T)))
            org.T = project_T(Ts, org.t_cap, org.t_scope)
            out[f"{name}_{sc}"] = D9.organ_only(lr, org, world, seed)
    org, lr = D6.make_build("none")("d6-none", "native", seed, M)
    out["untrained"] = D9.organ_only(lr, org, world, seed)
    return out


if __name__ == "__main__":
    rng = np.random.default_rng(20261009)
    rows = []
    for M in (12, 24):
        for seed in (101, 102, 103, 104):
            r = implant(seed, M, rng); r.update(M=M, seed=seed); rows.append(r)
            print(json.dumps({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()}), flush=True)
    json.dump(rows, open(os.path.join(HERE, "artifacts", "dev", "law_c2_implant.json"), "w"), indent=1)
    for M in (12, 24):
        R = [r for r in rows if r["M"] == M]
        print(M, {k: round(float(np.mean([r[k] for r in R])), 3) for k in R[0] if k not in ("M", "seed")})

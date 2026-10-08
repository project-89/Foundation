#!/usr/bin/env python3
"""C3 (dev): is the organ's realization gap the DRIVE CAP? Implant the feature-space least-squares T (C2's LS, 'max'
scaling: largest |T_ijk| = cap) into a real W1 organism with t_cap in {0.5 (W1), 1, 2, 4, 8} and measure organ-only
accuracy through the actual settle. Same seeds/cues as C2 (fresh rng stream)."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import law_c1_organ_capacity as C1  # noqa: E402
import probe_d6_churn as D6  # noqa: E402
import probe_d9_organ as D9  # noqa: E402
from organism_w1 import project_T  # noqa: E402
P = D6.P
CAPS = (0.5, 1.0, 2.0, 4.0, 8.0)

if __name__ == "__main__":
    rng = np.random.default_rng(20261010)
    rows = []
    for M in (12, 24):
        for seed in (101, 102, 103, 104):
            world = P.G.make_bandit_world(seed, n_a=M); cues = world.cues("A"); codes = world.action_codes
            Xtr, ytr = C1.feats(world, cues, rng, C1.TRAIN_PER_CUE)
            T = np.linalg.solve(Xtr.conj().T @ Xtr + np.eye(120), Xtr.conj().T @ np.exp(1j * codes[ytr])).T
            r = {"M": M, "seed": seed}
            for cap in CAPS:
                org, lr = D6.make_build("none")("d6-none", "native", seed, M)
                org.t_cap = cap
                org.T = project_T(T * (cap / np.abs(T).max()), cap, org.t_scope)
                r[f"cap{cap:g}"] = D9.organ_only(lr, org, world, seed)
            rows.append(r); print(json.dumps({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()}), flush=True)
    json.dump(rows, open(os.path.join(HERE, "artifacts", "dev", "law_c3_cap.json"), "w"), indent=1)
    for M in (12, 24):
        R = [r for r in rows if r["M"] == M]
        print(M, {f"cap{c:g}": round(float(np.mean([r[f'cap{c:g}'] for r in R])), 3) for c in CAPS})

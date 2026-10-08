#!/usr/bin/env python3
"""C4 (dev): is the organ's realization gap BACK-ACTION onto the sensory layer? H_T is reciprocal (an energy term):
the same T that drives L from sensory pairs pushes P away from the cue. Implant C2's least-squares T at cap c and
raise the EAR clamp strength on P (W1 clamp 6.0) by a factor m. If back-action is the limit, accuracy should recover
as m grows, and the best cap should grow with m."""
import dataclasses, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import law_c1_organ_capacity as C1  # noqa: E402
import probe_d6_churn as D6  # noqa: E402
import probe_d9_organ as D9  # noqa: E402
from organism_w1 import project_T  # noqa: E402
P = D6.P
CAPS, MULTS = (0.5, 2.0), (1, 4, 16)

if __name__ == "__main__":
    rng = np.random.default_rng(20261011)
    rows = []
    for M in (12, 24):
        for seed in (101, 102, 103, 104):
            world = P.G.make_bandit_world(seed, n_a=M); cues = world.cues("A"); codes = world.action_codes
            Xtr, ytr = C1.feats(world, cues, rng, C1.TRAIN_PER_CUE)
            T = np.linalg.solve(Xtr.conj().T @ Xtr + np.eye(120), Xtr.conj().T @ np.exp(1j * codes[ytr])).T
            r = {"M": M, "seed": seed}
            for cap in CAPS:
                for m in MULTS:
                    org, lr = D6.make_build("none")("d6-none", "native", seed, M)
                    org.t_cap = cap
                    org.T = project_T(T * (cap / np.abs(T).max()), cap, org.t_scope)
                    org.phys = dataclasses.replace(org.phys, clamp_strength=org.phys.clamp_strength * m)
                    r[f"c{cap:g}_m{m}"] = D9.organ_only(lr, org, world, seed)
            rows.append(r); print(json.dumps({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()}), flush=True)
    json.dump(rows, open(os.path.join(HERE, "artifacts", "dev", "law_c4_backaction.json"), "w"), indent=1)
    for M in (12, 24):
        R = [r for r in rows if r["M"] == M]
        print(M, {k: round(float(np.mean([r[k] for r in R])), 3) for k in R[0] if k not in ("M", "seed")})

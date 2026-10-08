#!/usr/bin/env python3
"""C5 (dev): test ReciprocalBackAction (C2)'s prediction that the OPTIMAL organ coupling scales in proportion to the
clamp stiffness (g* = kappa / (b sqrt 6)). Implant C2's least-squares T at 24 cues, sweep the cap (largest |T_ijk|)
over a log grid at clamp x1, x4, x16, and locate the best cap per clamp (organ-only accuracy, real settle)."""
import dataclasses, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import law_c1_organ_capacity as C1  # noqa: E402
import probe_d6_churn as D6  # noqa: E402
import probe_d9_organ as D9  # noqa: E402
from organism_w1 import project_T  # noqa: E402
P = D6.P
CAPS = tuple(2.0 ** k for k in range(-12, 4))   # extended below the first grid, whose smallest cap won everywhere
MULTS = (1, 4, 16)

if __name__ == "__main__":
    rng = np.random.default_rng(20261012)
    acc = {(m, c): [] for m in MULTS for c in CAPS}
    for seed in (101, 102, 103, 104):
        world = P.G.make_bandit_world(seed, n_a=24); cues = world.cues("A"); codes = world.action_codes
        Xtr, ytr = C1.feats(world, cues, rng, C1.TRAIN_PER_CUE)
        T = np.linalg.solve(Xtr.conj().T @ Xtr + np.eye(120), Xtr.conj().T @ np.exp(1j * codes[ytr])).T
        for m in MULTS:
            for cap in CAPS:
                org, lr = D6.make_build("none")("d6-none", "native", seed, 24)
                org.t_cap = cap
                org.T = project_T(T * (cap / np.abs(T).max()), cap, org.t_scope)
                org.phys = dataclasses.replace(org.phys, clamp_strength=org.phys.clamp_strength * m)
                acc[(m, cap)].append(D9.organ_only(lr, org, world, seed))
        print("seed", seed, "done", flush=True)
    res = {f"x{m}": {f"{c:g}": round(float(np.mean(acc[(m, c)])), 3) for c in CAPS} for m in MULTS}
    print(json.dumps(res, indent=1))
    for m in MULTS:
        best = max(CAPS, key=lambda c: np.mean(acc[(m, c)]))
        print(f"clamp x{m:2d}: best cap {best:g}  (acc {np.mean(acc[(m, best)]):.3f})")
    json.dump(res, open(os.path.join(HERE, "artifacts", "dev", "law_c5_optimum_wide.json"), "w"), indent=1)

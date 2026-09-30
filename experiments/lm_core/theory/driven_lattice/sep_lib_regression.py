"""Regression: sep_lib reproduces §7 (pattern_separation_seeds.json) exactly for seed 7171, dg256/dense256, seq + hebbcov."""
import json, os
import numpy as np
from sep_lib import Code, random_rows, family, evaluate, ep_episode, hebb

here = os.path.dirname(os.path.abspath(__file__))
ref = json.load(open(os.path.join(here, "pattern_separation_seeds.json")))
seed, bad = 7171, 0
for cname, k in [("dg256", 26), ("dense256", 256)]:
    code = Code(random_rows(seed, 256), k)
    for arm in ["seq", "hebbcov"]:
        for fam in ["structured", "unrelated"]:
            pats, dm = family(fam, seed)
            codes = [code.encode(p) for p in pats]
            C = np.zeros((256, 256), complex)
            for n, phi in enumerate(pats):
                ep = 0
                if arm == "hebbcov":
                    C = hebb(codes[:n + 1], k, True)
                else:
                    rng = np.random.default_rng([seed, 3, n]); streak = 0
                    while ep < 400:
                        C = ep_episode(C, phi, code, rng); ep += 1
                        streak = streak + 1 if evaluate(C, code, n, pats, codes[:n + 1], None, rng, ncue=2)[0] >= 0.8 else 0
                        if streak >= 3:
                            break
                if n == len(pats) - 1:
                    ev = [evaluate(C, code, j, pats, codes[:n + 1], dm[j] if fam == "structured" else None,
                                   np.random.default_rng([seed, 4, n, j])) for j in range(n + 1)]
                    r = ref[f"{cname}/{arm}/{fam}/{seed}"][n]
                    got = {"completion": [round(e[0], 2) for e in ev], "identity": [round(e[2], 2) for e in ev],
                           "identity_nn": [round(e[3], 2) for e in ev], "episodes": ep}
                    for f in got:
                        if got[f] != r[f]:
                            bad += 1; print("MISMATCH", cname, arm, fam, f, got[f], r[f])
            print(cname, arm, fam, "checked", flush=True)
print("REGRESSION mismatches:", bad)

#!/usr/bin/env python3
"""Two-sided identity decision at the register's looks (failures 3-6, levels 0.002 x 3, 0.044), own n = 32 or 8.
Per trial: p_same (two_class_p statistic, 1999 relabelings) and p_near (L1 statistic vs the overlap-0.9 near-copy
tables). Rules compared, as P(outcome by failure 6):
  split      p_same <= a at some look (current split side)
  split_tb   p_same <= a and p_near > a at that look (split only if the failures are not ALSO positively 'same')
  changed    p_near <= a at some look before any split
argv: [TRIALS]"""
import os, sys, json  # noqa: E401
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import probe_identity_power as P  # noqa: E402

SCHED = (0.002, 0.002, 0.002, 0.044)
TAB = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "l1_near_tables.npz"))


def near_p(n, k, t):
    x = TAB[f"n{n}_k{k}"]
    return float((1 + len(x) - np.searchsorted(x, t, side="left")) / (len(x) + 1))


def main():
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    rng = np.random.default_rng(91)
    for n in (32, 8):
        for rho in (1.0, 0.9, 0.85, 0.8):
            kap = P.kappa_for(rho) if rho < 1 else None
            cnt = {"split": 0, "split_tb": 0, "changed": 0, "changed_tb": 0, "both_reject_once": 0}
            for _ in range(trials):
                code = rng.uniform(-np.pi, np.pi, P.D)
                code2 = code if kap is None else (code + rng.vonmises(0.0, kap, P.D) + np.pi) % (2 * np.pi) - np.pi
                O, Fall = P.obs(code, rng, n), P.obs(code2, rng, 6)
                s = stb = ch = chtb = both = False
                for k, a in zip((3, 4, 5, 6), SCHED):
                    F = Fall[:k]
                    ps = P.perm_p(O, F, rng, 1999)
                    pn = near_p(n, k, P.l1_stat(O, F))
                    both |= (ps <= a and pn <= a)
                    if not (s or ch):
                        if ps <= a:
                            s = True
                        elif pn <= a:
                            ch = True
                    if not (stb or chtb):
                        if ps <= a and pn > a:
                            stb = True
                        elif pn <= a and ps > a:
                            chtb = True
                cnt["split"] += s
                cnt["split_tb"] += stb
                cnt["changed"] += ch
                cnt["changed_tb"] += chtb
                cnt["both_reject_once"] += both
            print(json.dumps({"n_own": n, "rho": rho, **{k: round(v / trials, 3) for k, v in cnt.items()}, "trials": trials}), flush=True)


if __name__ == "__main__":
    main()

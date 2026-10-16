#!/usr/bin/env python3
"""Does reward selection of the OWN list inflate false splits on a genuine rule change?

The register's own list holds only presentations it answered correctly; a genuine rule change's failures are every
presentation. If success depends on how clean a presentation is, own observations are cleaner than failures and the
two-class statistic (pairwise overlaps) sees a difference that is not a different stimulus. Model: a presentation
succeeds unless its match to the true code is in the lowest q fraction (q = the register's error rate); own = n
successes, failures = k unselected presentations of the SAME stimulus. Reports P(split) under the organism schedule
(looks 3-6 at 0.002 x 3, 0.044) with 1999 relabelings, and the L1 near-side P('changed').
argv: [TRIALS]"""
import os, sys, json  # noqa: E401
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import probe_identity_power as P  # noqa: E402

SCHED = (0.002, 0.002, 0.002, 0.044)


def main():
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    rng = np.random.default_rng(77)
    # match-to-code quantiles for the selection threshold
    code = rng.uniform(-np.pi, np.pi, P.D)
    X = P.obs(code, rng, 20000)
    z = np.exp(1j * code) / np.sqrt(P.D)
    mref = np.abs(X @ z.conj())
    for n in (4, 8, 32):
        for q in (0.0, 0.05, 0.15, 0.3):
            thr = float(np.quantile(mref, q)) if q > 0 else -1.0
            split = 0
            for _ in range(trials):
                code = rng.uniform(-np.pi, np.pi, P.D)
                z = np.exp(1j * code) / np.sqrt(P.D)
                own = []
                while len(own) < n:
                    u = P.obs(code, rng, 1)[0]
                    if abs(np.vdot(z, u)) >= thr:
                        own.append(u)
                O = np.stack(own)
                Fall = P.obs(code, rng, 6)
                ps = [P.perm_p(O, Fall[:k], rng, 1999) for k in (3, 4, 5, 6)]
                split += any(p <= a for p, a in zip(ps, SCHED))
            print(json.dumps({"n_own": n, "q_err": q, "false_split": round(split / trials, 3), "trials": trials}), flush=True)


if __name__ == "__main__":
    main()

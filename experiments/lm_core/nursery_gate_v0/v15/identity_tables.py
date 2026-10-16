#!/usr/bin/env python3
"""Tabulate the L1 identity statistic under the NEAR-COPY hypothesis, for the learner's two-sided identity decision.

Statistic (L1Law; probe_identity_power.l1_stat): T = mean over the k failures of |<c_own, u_f>|, with c_own the
normalised sum of the memory's n own observations. Observations follow the W1 world exactly (von Mises kappa = 4,
5 of 16 sites masked, unit_obs). Near-copy codes are the original code plus von Mises noise of mean resultant RHO0
(suites_v013.similar_world's construction). T is stochastically larger for closer copies, so P(T >= t | overlap rho)
<= P(T >= t | RHO0) for every rho <= RHO0: a 'changed' call at level beta when P_near(T >= t_obs) <= beta wrongly
overwrites a near-copy's memory with probability <= beta, for every near-copy at least as different as RHO0.
The distribution does not depend on the code (per-site rotation invariance), so one table per (n, k) serves all cues.
Output: results/l1_near_tables.npz with key 'n{n}_k{k}' -> sorted samples, plus 'rho0', 'M'.
argv: [RHO0 (default 0.9)] [M (default 4000)]"""
import os, sys, time  # noqa: E401
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import probe_identity_power as P  # noqa: E402

N_RANGE, K_RANGE = range(3, 33), range(3, 17)


def main():
    rho0 = float(sys.argv[1]) if len(sys.argv) > 1 else 0.9
    M = int(sys.argv[2]) if len(sys.argv) > 2 else 4000
    kap = P.kappa_for(rho0)
    rng = np.random.default_rng([20261016, int(rho0 * 1000)])
    t0 = time.time()
    samples = {(n, k): np.empty(M) for n in N_RANGE for k in K_RANGE}
    kmax = max(K_RANGE)
    for n in N_RANGE:
        for i in range(M):
            code = rng.uniform(-np.pi, np.pi, P.D)
            code2 = (code + rng.vonmises(0.0, kap, P.D) + np.pi) % (2 * np.pi) - np.pi
            O, F = P.obs(code, rng, n), P.obs(code2, rng, kmax)
            c = O.sum(0)
            c = c / max(np.linalg.norm(c), 1e-12)
            m = np.abs(F.conj() @ c)
            cm = np.cumsum(m) / np.arange(1, kmax + 1)
            for k in K_RANGE:
                samples[(n, k)][i] = cm[k - 1]
    out = {f"n{n}_k{k}": np.sort(v) for (n, k), v in samples.items()}
    out["rho0"], out["M"] = np.array(rho0), np.array(M)
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "l1_near_tables.npz")
    np.savez_compressed(path, **out)
    print(f"wrote {path}: {len(samples)} tables, M = {M}, rho0 = {rho0}, {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()

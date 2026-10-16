#!/usr/bin/env python3
"""Decision-level feasibility probe for the identity decision (no organism; the world's own noise model).

Question: with the organism's sample sizes (own list n = 8 or 32 unit observations; failures k = 3..6) and the alpha
budget 0.05, how often does each test call a SPLIT (a) when the failures come from the SAME stimulus (false split),
(b) when they come from a NEAR-COPY whose code has mean resultant rho with the original (power)?

Observations follow world1.World1.present exactly: von Mises kappa = 4 phase noise per site, 5 of 16 sites masked,
unit_obs normalisation. Near-copy codes follow suites_v013.similar_world (code + von Mises noise of mean resultant rho).

Tests (each applied at looks k = 3, 4, 5, 6 with a schedule of per-look alphas):
  perm199   the learner's two_class_p as written (199 relabelings: smallest attainable p = 0.005)
  permX     the same statistic, exact over all relabelings when there are at most 20000, else 19999 relabelings
  l1        L1-law test: statistic = mean over the k failures of |<c_own, u_f>| (c_own the normalised own centroid);
            its null distribution under the same stimulus does not depend on the code (per-site rotation invariance),
            so it is tabulated once per (n, k) by simulation (lower tail = different stimulus). Continuous p-values.
Schedules: 'organism' (0.002, 0.002, 0.002, 0.044: v0.15 FIX_ALPHA_LOOKS, PermutationTest.organism_split_schedule_le),
'equal' (0.0125 at each look). Both spend 0.05.
argv: [TRIALS (default 600)] [OUT json]"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import itertools, json, math, sys, time  # noqa: E401,E402
import numpy as np  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v09"))
from scipy_free_bessel import iv_ratio  # noqa: E402

D, KAPPA, NMASK = 16, 4.0, 5
LOOKS = tuple(int(x) for x in os.environ.get("PROBE_LOOKS", "3,4,5,6").split(","))
SCHED = ({"organism": (0.002, 0.002, 0.002, 0.044), "equal": (0.0125,) * 4} if LOOKS == (3, 4, 5, 6) else
         {"equal": (0.05 / len(LOOKS),) * len(LOOKS), "late": tuple([0.01 / (len(LOOKS) - 1)] * (len(LOOKS) - 1) + [0.04])})
NS = tuple(int(x) for x in os.environ.get("PROBE_NS", "8,32").split(","))


def kappa_for(rho):
    lo, hi = 1e-6, 1e4
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if iv_ratio(1, mid) < rho else (lo, mid)
    return math.sqrt(lo * hi)


def obs(code, rng, n):
    th = code[None, :] + rng.vonmises(0.0, KAPPA, size=(n, D))
    mask = np.ones((n, D), bool)
    np.put_along_axis(mask, np.argsort(rng.random((n, D)), axis=1)[:, :NMASK], False, axis=1)   # 5 random sites off
    u = np.where(mask, np.exp(1j * th), 0.0)
    return u / np.linalg.norm(u, axis=1, keepdims=True)


def perm_stats(P, L):
    """two_class_p's statistic D for every label row of L (True = failure class), vectorised."""
    A, B = (~L).astype(float), L.astype(float)
    na, nb = A.sum(1), B.sum(1)
    saa = np.einsum("bi,ij,bj->b", A, P, A) - na
    sbb = np.einsum("bi,ij,bj->b", B, P, B) - nb
    caa = saa / (na * (na - 1))
    cbb = np.where(nb > 1, sbb / np.maximum(nb * (nb - 1), 1), caa)
    return 0.5 * (caa + cbb) - np.einsum("bi,ij,bj->b", A, P, B) / (na * nb)


def perm_p(O, F, rng, n_perm):
    X = np.concatenate([O, F])
    P = np.abs(X.conj() @ X.T)
    n, k = len(O), len(F)
    lab = np.r_[np.zeros(n, bool), np.ones(k, bool)]
    d0 = perm_stats(P, lab[None, :])[0]
    if n_perm == "exact":
        N = n + k
        if math.comb(N, k) <= 20000:
            L = np.zeros((math.comb(N, k), N), bool)
            for i, c in enumerate(itertools.combinations(range(N), k)):
                L[i, list(c)] = True
            s = perm_stats(P, L)
            return float(np.mean(s >= d0 - 1e-12))          # exact: the observed labelling is one of the rows
        n_perm = 19999
    L = np.stack([rng.permutation(lab) for _ in range(n_perm)])
    return float((1 + np.sum(perm_stats(P, L) >= d0)) / (n_perm + 1))


def l1_stat(O, F):
    c = O.sum(0)
    c = c / max(np.linalg.norm(c), 1e-12)
    return float(np.mean(np.abs(F.conj() @ c)))


def l1_null(n, k, rng, M=40000):
    out = np.empty(M)
    for i in range(M):
        code = rng.uniform(-np.pi, np.pi, D)
        X = obs(code, rng, n + k)
        out[i] = l1_stat(X[:n], X[n:])
    return np.sort(out)


def main():
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 600
    out_path = sys.argv[2] if len(sys.argv) > 2 else None
    rng = np.random.default_rng(20261016)
    t0 = time.time()
    nulls = {(n, k): l1_null(n, k, rng) for n in NS for k in LOOKS}
    print(json.dumps({"null_tables_s": round(time.time() - t0, 1)}), flush=True)
    rows = []
    for n in NS:
        for rho in (1.0, 0.95, 0.9, 0.85, 0.8, 0.7):
            kap = kappa_for(rho) if rho < 1 else None
            rej = {(t, s): 0 for t in ("perm199", "permX", "l1") for s in SCHED}
            rej_k6 = {t: 0 for t in ("perm199", "permX", "l1")}
            minp = {t: [] for t in ("perm199", "permX", "l1")}
            ovl = []
            for _ in range(trials):
                code = rng.uniform(-np.pi, np.pi, D)
                code2 = code if kap is None else (code + rng.vonmises(0.0, kap, D) + np.pi) % (2 * np.pi) - np.pi
                ovl.append(float(np.abs(np.exp(1j * (code2 - code)).mean())))
                O, Fall = obs(code, rng, n), obs(code2, rng, LOOKS[-1])
                ps = {"perm199": [], "permX": [], "l1": []}
                for k in LOOKS:
                    F = Fall[:k]
                    ps["perm199"].append(perm_p(O, F, rng, 199))
                    ps["permX"].append(perm_p(O, F, rng, "exact"))
                    nt = nulls[(n, k)]
                    ps["l1"].append(float((1 + np.searchsorted(nt, l1_stat(O, F), side="right")) / (len(nt) + 1)))
                for t, pl in ps.items():
                    minp[t].append(min(pl))
                    rej_k6[t] += pl[-1] <= 0.05
                    for s, al in SCHED.items():
                        rej[(t, s)] += any(p <= a for p, a in zip(pl, al))
            row = {"n_own": n, "rho": rho, "overlap_mean": round(float(np.mean(ovl)), 3), "trials": trials}
            for (t, s), v in rej.items():
                row[f"{t}_{s}"] = round(v / trials, 3)
            for t, v in rej_k6.items():
                row[f"{t}_k6_at_0.05"] = round(v / trials, 3)
            for t, v in minp.items():
                row[f"{t}_floor"] = round(float(np.min(v)), 4)
            rows.append(row)
            print(json.dumps(row), flush=True)
    if out_path:
        json.dump({"trials": trials, "rows": rows, "secs": round(time.time() - t0, 1)}, open(out_path, "w"), indent=1)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""D85 (v0.14 dev, no organism training): power of identity tests that decide "same stimulus, rule changed" (revise) vs
"similar new stimulus" (protect + split), on W1's ACTUAL presentation model (von Mises kappa = 4, 1/3 masked, unit_obs).

For an A cue X with n own (rewarded) presentations and k conflict presentations drawn from Y (Y = X: a genuine rule change;
Y = suites_v013.similar_world's perturbed copy at code-overlap rho), each test outputs REVISE (accept same), PROTECT
(reject same) or DEFER:
- v012e:    the registered one-sided test: mean conflict match to X's centroid >= LOO mean - z_a sd / sqrt(k) -> REVISE,
            else DEFER (never PROTECT on its own).
- pair_t:   LOO-free PAIRWISE version (PrototypeCentroidLaw: pairwise means carry no in-sample bias): o_i = mean_{i'!=i}
            |<u_i,u_i'>| (own), m_j = mean_i |<u_i, v_j>| (conflict); Welch one-sided t; REVISE if not rejected at alpha.
- sprt:     equivalence by sequential probability ratio on the pairwise statistic: H_same: E m = E o; H_diff: E m <=
            E o - delta, delta = (1 - rho_sep) * E o (rho_sep the separation the organism commits to, here 0.9).
            REVISE when the LLR clears log((1-b)/a), PROTECT when below log(b/(1-a)), DEFER otherwise.
- two_class: H_diff predicts the conflict group is more coherent with ITSELF than with X: D = (c_XX + c_YY)/2 - c_XY on
            pairwise means; null spread by a permutation of the pooled presentations (exact for exchangeable data).
Output: decision rates by (rho, k, n) over seeds x cues x draws."""
import json, os, sys
import numpy as np
from statistics import NormalDist
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import suites_v013 as S13  # noqa: E402  (sets the W1 import paths)
from world1 import make_bandit_world  # noqa: E402,F401

ALPHA, BETA, RHO_SEP = 0.01, 0.05, 0.9
ZA = NormalDist().inv_cdf(1 - ALPHA)


def unit_obs(cue, mask):
    u = np.where(mask, np.exp(1j * cue), 0.0)
    return u / max(np.linalg.norm(u), 1e-12)


def draw(world, c, rng, n):
    cue, msk = world.present(c, rng, n)
    return np.stack([unit_obs(cue[i], msk[i]) for i in range(n)])


def pairwise_abs(U, V):
    return np.abs(U.conj() @ V.T)


def tests(O, F, rng, n_perm=200):
    n, k = len(O), len(F)
    tot = O.sum(axis=0)
    loo = np.array([abs(np.vdot((tot - u) / max(np.linalg.norm(tot - u), 1e-12), u)) for u in O])
    c = tot / max(np.linalg.norm(tot), 1e-12)
    m_f = float(np.mean([abs(np.vdot(c, v)) for v in F]))
    mu, sd = float(loo.mean()), float(loo.std(ddof=1))
    out = {"v012e": "REVISE" if m_f >= mu - ZA * sd / np.sqrt(k) else "DEFER"}
    P = pairwise_abs(O, O); np.fill_diagonal(P, np.nan)
    o = np.nanmean(P, axis=1)
    m = pairwise_abs(O, F).mean(axis=0)
    so, sm = o.std(ddof=1), (m.std(ddof=1) if k > 1 else o.std(ddof=1))
    se = np.sqrt(so ** 2 / n + sm ** 2 / k)
    t = (o.mean() - m.mean()) / max(se, 1e-12)
    out["pair_t"] = "REVISE" if t < ZA else "DEFER"
    delta = (1 - RHO_SEP) * o.mean()
    sig2 = max(so ** 2, 1e-12)
    llr = k * delta / sig2 * (m.mean() - (o.mean() - delta / 2))   # Gaussian SPRT, H_same (mean o) vs H_diff (o - delta)
    out["sprt"] = "REVISE" if llr >= np.log((1 - BETA) / ALPHA) else ("PROTECT" if llr <= np.log(BETA / (1 - ALPHA)) else "DEFER")
    X = np.concatenate([O, F]); lab = np.r_[np.zeros(n, bool), np.ones(k, bool)]
    PP = pairwise_abs(X, X)

    def stat(l):
        a, b = ~l, l
        cxx = PP[np.ix_(a, a)][~np.eye(a.sum(), dtype=bool)].mean()
        cyy = PP[np.ix_(b, b)][~np.eye(b.sum(), dtype=bool)].mean() if b.sum() > 1 else cxx
        return (cxx + cyy) / 2 - PP[np.ix_(a, b)].mean()
    d0 = stat(lab)
    null = np.array([stat(rng.permutation(lab)) for _ in range(n_perm)])
    p = (1 + (null >= d0).sum()) / (n_perm + 1)
    out["two_class"] = "PROTECT" if p <= ALPHA * 5 else "REVISE"       # alpha*5 = 0.05: permutation resolution 1/201
    return out


def main():
    seeds = [101, 102, 103, 104, 105, 106, 107, 108]
    rhos = [0.6, 0.7, 0.8, 0.9, 0.95, 1.0]
    ks, ns = [2, 3, 4, 6, 8], [8, 32]
    res = {}
    for rho in rhos:
        for seed in seeds:
            world, _ = S13.similar_world(seed, rho if rho < 1 else 0.8)
            A = world.cues("A"); S = world.sets["S"]
            rng = np.random.default_rng([seed, 85, int(rho * 100)])
            for i, cx in enumerate(A):
                cy = cx if rho == 1.0 else S[i]
                for n in ns:
                    for k in ks:
                        for _ in range(4):
                            O, F = draw(world, cx, rng, n), draw(world, cy, rng, k)
                            for name, dec in tests(O, F, rng).items():
                                key = f"rho={rho}|n={n}|k={k}|{name}"
                                d = res.setdefault(key, {"REVISE": 0, "PROTECT": 0, "DEFER": 0})
                                d[dec] += 1
    rates = {key: {d: round(v / sum(c.values()), 3) for d, v in c.items()} for key, c in res.items()}
    out = os.path.join(HERE, "artifacts", "dev", "probe_d85_identity_power.json")
    json.dump(rates, open(out, "w"), indent=1)
    for name in ("v012e", "pair_t", "sprt", "two_class"):
        print(f"== {name}: P(REVISE) [P(PROTECT)] by rho (rows) x k (cols), n=32")
        for rho in rhos:
            row = []
            for k in ks:
                r = rates[f"rho={rho}|n=32|k={k}|{name}"]
                row.append(f"{r['REVISE']:.2f}[{r['PROTECT']:.2f}]")
            print(f"  rho={rho:<4}", " ".join(row))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""D100 (v0.14 dev; Lean <-> organism correspondence for edge E30): the organism's two-class identity test
(learners_v014_dev.two_class_p) against `PermutationTest.perm_pvalue_le_alpha` (Foundation/Rung0_Substrate/
PermutationTest.lean): for an exchangeable vector of m + 1 statistics, P((1 + #{j != 0 : x_0 <= x_j}) / (m + 1) <= alpha)
<= alpha. The organism's p-value is exactly that form with the observed labelling as x_0 and m = n_perm random
relabelings (a Monte Carlo permutation test, exchangeable under H0).

H0 rows (the guarantee): own presentations O (n) and failing presentations F (k) are iid W1 presentations of ONE stimulus
(W1's actual presentation model: von Mises kappa = 4, 1/3 masked, unit_obs), so the pooled n + k presentations are
exchangeable. Prediction: P(p <= alpha) <= alpha for every (n, k, alpha). Verdict MATCH iff every cell's rate is at most
alpha + 3 binomial standard errors.
Teeth (negative control): the same test with the observed statistic's tie handling broken (strict > instead of >=)
must exceed alpha in some cell; and the H1 rows (F from a rho = 0.8 near-copy) show the test's power.
Writes artifacts/dev/probe_d100_permtest_validity.json and prints one JSON summary line."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import suites_v013 as S13  # noqa: E402  (sets the W1 import paths)
from learners_v014_dev import two_class_p  # noqa: E402
from probe_d85_identity_power import draw  # noqa: E402

ALPHAS = (0.01, 0.05, 0.10)


def two_class_p_strict(O, F, rng, n_perm=199):
    """Negative control: ties counted against the observed statistic (> instead of >=): anti-conservative."""
    X = np.concatenate([O, F]); n, k = len(O), len(F)
    P = np.abs(X.conj() @ X.T)
    lab = np.r_[np.zeros(n, bool), np.ones(k, bool)]

    def stat(l):
        a, b = ~l, l
        na, nb = a.sum(), b.sum()
        Paa, Pbb = P[np.ix_(a, a)], P[np.ix_(b, b)]
        caa = (Paa.sum() - np.trace(Paa)) / (na * (na - 1))
        cbb = (Pbb.sum() - np.trace(Pbb)) / (nb * (nb - 1)) if nb > 1 else caa
        return (caa + cbb) / 2 - P[np.ix_(a, b)].mean()
    d0 = stat(lab)
    gt = sum(stat(rng.permutation(lab)) > d0 for _ in range(n_perm))
    return (1 + gt) / (n_perm + 1)


def main():
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    seeds = (101, 102, 103, 104)
    cells = [(8, 2), (8, 4), (32, 2), (32, 4), (32, 8)]
    out = {"h0": {}, "h1_rho08": {}, "strict_control": {}}
    for (n, k) in cells:
        ps, ps_strict, ps_h1 = [], [], []
        for seed in seeds:
            world, _ = S13.similar_world(seed, 0.8)
            A = world.cues("A"); S = world.sets["S"]
            rng = np.random.default_rng([seed, 100, n, k])
            for t in range(trials // len(seeds)):
                i = t % len(A)
                O, F = draw(world, A[i], rng, n), draw(world, A[i], rng, k)
                ps.append(two_class_p(O, F, rng)[0])
                if t % 4 == 0:
                    ps_strict.append(two_class_p_strict(O, F, rng))
                    ps_h1.append(two_class_p(O, draw(world, S[i], rng, k), rng)[0])
        ps, ps_strict, ps_h1 = map(np.array, (ps, ps_strict, ps_h1))
        key = f"n={n}|k={k}"
        out["h0"][key] = {str(a): [float((ps <= a).mean()), len(ps)] for a in ALPHAS}
        out["strict_control"][key] = {str(a): [float((ps_strict <= a).mean()), len(ps_strict)] for a in ALPHAS}
        out["h1_rho08"][key] = {str(a): [float((ps_h1 <= a).mean()), len(ps_h1)] for a in ALPHAS}
    ok = True
    worst = 0.0
    for key, d in out["h0"].items():
        for a, (r, m) in d.items():
            a = float(a); se = np.sqrt(a * (1 - a) / m)
            worst = max(worst, (r - a) / se)
            ok &= r <= a + 3 * se
    teeth = any(r > float(a) + 3 * np.sqrt(float(a) * (1 - float(a)) / m)
                for d in out["strict_control"].values() for a, (r, m) in d.items())
    out["verdict"] = "MATCH" if ok else "MISMATCH"
    out["worst_excess_in_se"] = float(worst)
    out["strict_control_exceeds_alpha"] = bool(teeth)
    path = os.path.join(HERE, "artifacts", "dev", "probe_d100_permtest_validity.json")
    json.dump(out, open(path + ".tmp", "w"), indent=1); os.replace(path + ".tmp", path)
    print(json.dumps({"verdict": out["verdict"], "worst_excess_in_se": round(worst, 2), "teeth": bool(teeth)}))


if __name__ == "__main__":
    main()

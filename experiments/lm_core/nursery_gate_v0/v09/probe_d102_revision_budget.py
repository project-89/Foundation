#!/usr/bin/env python3
"""D102 (v0.14 dev, no organism training): the revise/split DECISION SEQUENCE against the Gate's R5 budget.

V014g failed R5 on dev seed 102 (curve all 0 over the 10 REVISE_EPISODES; seed 101 flipped at episode 7). Its rule runs
the two-class permutation test at EVERY failure k >= 2 of an evidence run (split on p <= 0.05) and may revise only at
k >= K_REV = 6 (and only if the registered one-sided V012e check also passes). Repeated looks inflate the false-split
rate on a GENUINE rule change (each look is valid at alpha by PermutationTest.perm_pvalue_le_alpha, but the family of
looks is not), and a split restarts the run, which the 10-episode budget cannot absorb.

Simulated on W1's presentation model (von Mises kappa = 4, 1/3 masked; probe_d85.draw): n = 32 own presentations of an
A cue; a run of failing presentations arriving one per episode from (genuine) the same stimulus or (near-copy) its
rho = 0.8 similar_world copy. The CUSUM gate first consults the identity rule at failure K_OPEN = 3 (the registered
leaky gate opens at K_MIN + 1). Rules:
  g6     V014g: test at every k >= K_OPEN (p <= .05 -> split); revise at k >= 6 if p > .05 AND the V012e check passes
  g6n    as g6 without the V012e check
  s6     single look: k < 6 -> defer; at k = 6: p <= .05 -> split, else revise          (FWER = alpha)
  s6a    alpha-spent: k < 6 at alpha_early = .002 each, at k = 6 alpha = .05 - (#early looks) * .002   (FWER <= .05)
  s5, s4 single look at k = 5 / 4
After a split the run restarts (K_OPEN more failures before the next look). Outputs per rule:
  genuine:   P(revise by episode 8) (leaves 2 elimination failures inside 10), P(revise by episode 10), P(any split)
  near-copy: P(revise at the first decision) (the supersede risk per evidence run)."""
import json, os, sys
import numpy as np
from statistics import NormalDist
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import suites_v013 as S13  # noqa: E402
from learners_v014_dev import two_class_p  # noqa: E402
from probe_d85_identity_power import draw  # noqa: E402

K_OPEN, BUDGET = 3, 10
Z01 = NormalDist().inv_cdf(1 - 0.01)


def v012e_pass(O, F):
    tot = O.sum(axis=0)
    loo = np.array([abs(np.vdot((tot - u) / max(np.linalg.norm(tot - u), 1e-12), u)) for u in O])
    c = tot / max(np.linalg.norm(tot), 1e-12)
    m_f = float(np.mean([abs(np.vdot(c, v)) for v in F]))
    return m_f >= loo.mean() - Z01 * loo.std(ddof=1) / np.sqrt(len(F))


def run_rule(rule, O, stream, rng):
    """stream: failing presentations, one per episode. Returns (episode of revision or None, n_splits)."""
    start, splits, ep = 0, 0, 0
    while ep < len(stream):
        ep += 1
        k = ep - start
        if k < K_OPEN:
            continue
        F = stream[start:ep]
        kind, krev, a_late, a_early, v12 = rule
        if kind == "every":
            p = two_class_p(O, F, rng)[0]
            if p <= a_late:
                splits += 1; start = ep; continue
            if k >= krev and (not v12 or v012e_pass(O, F)):
                return ep, splits
        else:
            if k < krev:
                if a_early > 0 and two_class_p(O, F, rng)[0] <= a_early:
                    splits += 1; start = ep
                continue
            p = two_class_p(O, F, rng)[0]
            if p <= a_late:
                splits += 1; start = ep; continue
            return ep, splits
    return None, splits


RULES = {"g6": ("every", 6, 0.05, 0.0, True), "g6n": ("every", 6, 0.05, 0.0, False),
         "s6": ("single", 6, 0.05, 0.0, False), "s6a": ("single", 6, 0.05 - 3 * 0.002, 0.002, False),
         "s5": ("single", 5, 0.05, 0.0, False), "s4": ("single", 4, 0.05, 0.0, False)}


def main():
    reps = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    seeds = (101, 102, 103, 104, 105, 106, 107, 108)
    out = {}
    for name, rule in RULES.items():
        g8 = g10 = gs = nrev = ntot_g = ntot_s = 0
        for seed in seeds:
            world, _ = S13.similar_world(seed, 0.8)
            A = world.cues("A"); S = world.sets["S"]
            rng = np.random.default_rng([seed, 102, list(RULES).index(name)])
            for i, cx in enumerate(A):
                for _ in range(reps):
                    O = draw(world, cx, rng, 32)
                    ep, sp = run_rule(rule, O, draw(world, cx, rng, BUDGET), rng)
                    ntot_g += 1
                    g8 += ep is not None and ep <= BUDGET - 2
                    g10 += ep is not None
                    gs += sp > 0
                    ep_s, _ = run_rule(rule, O, draw(world, S[i], rng, BUDGET), rng)
                    ntot_s += 1
                    nrev += ep_s is not None
        out[name] = {"genuine_revise_by_8": round(g8 / ntot_g, 3), "genuine_revise_by_10": round(g10 / ntot_g, 3),
                     "genuine_any_split": round(gs / ntot_g, 3), "nearcopy_revise_within_10": round(nrev / ntot_s, 3),
                     "n": ntot_g}
        print(name, out[name], flush=True)
    path = os.path.join(HERE, "artifacts", "dev", "probe_d102_revision_budget.json")
    json.dump(out, open(path + ".tmp", "w"), indent=1); os.replace(path + ".tmp", path)


if __name__ == "__main__":
    main()

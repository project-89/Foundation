#!/usr/bin/env python3
"""T5 (theory first): does the body limit the READOUT of an IMPERFECT organ? T3: the PERFECT organ reads G2 equally
(0.72-0.76) in every body. T4: every learning body learns an organ of similar rule-alignment (rho_T 0.66-0.69), yet G2
ranges 0.26-0.63. T2 predicts the off-rule part of an imperfect organ exerts a WRONG pattern-completion pull on held-out
inputs that only a stiff clamp neutralizes.
SWAP: train the organ in body X (x1, phase16, x16; G2, 48 per cue, seeds 101-103), then implant that learned T into a
fresh body Y (same three) and read G2 held-out organ-only. Organ-only reads depend only on T and the body (hidden
quenched; no direct P-L couplings in this body plan). Prediction (readout-of-imperfect-organ): rows ~ equal, columns
differ -- the READ body sets accuracy, x16 best, whatever body trained the organ."""
import dataclasses, json, os, sys
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
BODIES = {"x1": ("full", 1), "phase16": ("phase", 16), "x16": ("full", 16)}


def setup(D6, body, seed, tag):
    kind, m = BODIES[body]
    org, lr = D6.make_build("none")("d6-none", "native", seed, tag)
    if kind == "full":
        org.phys = dataclasses.replace(org.phys, clamp_strength=6.0 * m, amp_max=30.0)
    else:
        org.body_mode, org.body_mult = kind, m
    return org, lr


def train_job(args):
    body, seed = args
    import probe_d6_churn as D6, body_modes as BM
    BM.install()
    org, lr = setup(D6, body, seed, 60)
    world = D6.P.G.make_factor_world(seed, "G2")
    D6.P.G2.train(lr, org, world, world.cues("train"), 48, np.random.default_rng([seed, 7, 60]), np.random.default_rng([seed, 8, 60]), False)
    return body, seed, org.T.copy()


def read_job(args):
    train_body, read_body, seed, T = args
    import probe_d6_churn as D6, body_modes as BM, probe_d10_clamp as D10
    BM.install()
    org, lr = setup(D6, read_body, seed, 60)
    org.t_cap = 10.0
    org.T = T
    world = D6.P.G.make_factor_world(seed, "G2")
    return train_body, read_body, seed, D10.organ_eval(lr, org, world, "test", 1)


if __name__ == "__main__":
    with mp.get_context("spawn").Pool(6) as pool:
        Ts = pool.map(train_job, [(b, s) for s in (101, 102, 103) for b in BODIES])
        reads = pool.map(read_job, [(tb, rb, s, T) for (tb, s, T) in Ts for rb in BODIES])
    acc = {}
    for tb, rb, s, a in reads:
        acc.setdefault((tb, rb), []).append(a)
    print("G2 held-out, organ-only read (mean over seeds 101-103). rows = body that TRAINED the organ; cols = body that READS it")
    print("train/read".ljust(12) + " " + " ".join(f"{b:>9s}" for b in BODIES))
    for tb in BODIES:
        print(f"{tb:12s} " + " ".join(f"{np.mean(acc[(tb, rb)]):9.3f}" for rb in BODIES))
    json.dump({f"{tb}->{rb}": acc[(tb, rb)] for tb in BODIES for rb in BODIES},
              open(os.path.join(HERE, "artifacts", "dev", "toy_t5_swap.json"), "w"), indent=1)

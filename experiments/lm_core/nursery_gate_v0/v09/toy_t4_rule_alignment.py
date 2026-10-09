#!/usr/bin/env python3
"""T4 (theory first): do bodies differ in WHAT the organ learns? T3-ideal showed every body READS the exact phase-
addition organ about equally (G2 ceiling 0.72-0.76), while trained G2 ranges 0.13-0.63: the body limits LEARNING.
Hypothesis (T2's exact pattern-completion pull, acting during learning): a soft clamp lets the organ drag its inputs
toward stored configurations, so EP reinforces MEMORIZED train combinations instead of the RULE.
Measure, per body (6) x seed (101-103), after training on G2 (48 per cue): the learned T's alignment with the ideal rule
tensor, rho_T = |<T_ideal, T>| / (|T_ideal| |T|) (complex inner product over the 16 x 120 entries), the fraction of |T|
mass on the 64 cross-half pairs and on the rule's 16 x 16 rule support, train vs held-out organ accuracy, and
capture during learning (B/(k_t + B) at the end). Prediction: rho_T is high in stiff bodies, low in soft/amp bodies,
and G2 tracks rho_T."""
import dataclasses, json, os, sys
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
BODIES = {"x1": ("full", 1), "x4": ("full", 4), "x16": ("full", 16), "x32": ("full", 32), "phase16": ("phase", 16), "amp16": ("amp", 16)}


def job(args):
    body, seed = args
    import probe_d6_churn as D6, body_modes as BM, probe_d10_clamp as D10, toy_t3_ideal_organ as T3
    BM.install()
    P_ = D6.P
    kind, m = BODIES[body]
    org, lr = D6.make_build("none")("d6-none", "native", seed, 60)
    if kind == "full":
        org.phys = dataclasses.replace(org.phys, clamp_strength=6.0 * m, amp_max=30.0)
    else:
        org.body_mode, org.body_mult = kind, m
    world = P_.G.make_factor_world(seed, "G2")
    P_.G2.train(lr, org, world, world.cues("train"), 48, np.random.default_rng([seed, 7, 60]), np.random.default_rng([seed, 8, 60]), False)
    Ti = T3.ideal_T(world, 1.0); T = org.T
    rho = float(abs(np.vdot(Ti, T)) / (np.linalg.norm(Ti) * np.linalg.norm(T) + 1e-12))
    support = np.abs(Ti) > 0
    return {"body": body, "seed": seed, "rho_T": rho, "T_norm": float(np.linalg.norm(T)),
            "mass_on_rule_support": float((np.abs(T[support]) ** 2).sum() / max((np.abs(T) ** 2).sum(), 1e-12)),
            "G2_test": D10.organ_eval(lr, org, world, "test", 1), "G2_train": D10.organ_eval(lr, org, world, "train", 0),
            "sleeps_accepted": int(sum(s[0] for s in lr.sleep_log))}


if __name__ == "__main__":
    rows = []
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "6"))) as pool:
        for r in pool.imap_unordered(job, [(b, s) for s in (101, 102, 103) for b in BODIES]):
            rows.append(r); print(json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()}), flush=True)
    json.dump(rows, open(os.path.join(HERE, "artifacts", "dev", "toy_t4_rule_alignment.json"), "w"), indent=1)
    print(f"\n{'body':8s} {'rho_T':>7s} {'rule-mass':>9s} {'G2 test':>8s} {'G2 train':>8s} {'sleeps':>6s}")
    for b in BODIES:
        R = [r for r in rows if r["body"] == b]; mm = lambda k: np.mean([r[k] for r in R])
        print(f"{b:8s} {mm('rho_T'):7.3f} {mm('mass_on_rule_support'):9.3f} {mm('G2_test'):8.3f} {mm('G2_train'):8.3f} {mm('sleeps_accepted'):6.1f}")
    rk = lambda v: np.argsort(np.argsort(v))
    x = [r["rho_T"] for r in rows]; y = [r["G2_test"] for r in rows]
    print("Spearman(rho_T, G2 test) over 18 points:", round(float(np.corrcoef(rk(x), rk(y))[0, 1]), 3))

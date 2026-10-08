#!/usr/bin/env python3
"""Meter dev L3-check: the LINEAR-RESPONSE readout (LinearResponseCapital.lean) on the v0.3 organisms. At zero nudge,
the free (cue-clamped) settle gives <U_o>_free(c) = mean over samples of sum_L (1 - cos(theta_L - code_o)) / 16 for every
outcome o — dF/db at b = 0 (Hellmann-Feynman). LR_int = the label-free split-half interaction gap (as SSC_int) on
-<U_o>. Same training as the M series (by seed); same arms as meter dev G. Prediction from the theorem: LR_int tracks
I_beh for every learner (no false positives), unlike SSC_int / SSC_F."""
import os, sys, json, time
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_v, "1")
import dataclasses
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import m_series as M  # noqa: E402
import gibbs_capital as GC  # noqa: E402
om, g3 = M.om, M.g3
REPS = 16
OUTNAME = os.environ.get("OUTNAME", "lr_capital.json")


def lr_table(org, world, seed):
    rng = np.random.default_rng([seed, 65])
    cues = world.cues("A"); codes = world.outcome_codes
    cue = np.repeat(np.array([world.cue_codes[c] for c in cues]), REPS, axis=0)
    th0 = rng.uniform(-np.pi, np.pi, (cue.shape[0], org.N))
    ph = org.phys
    _, smp = om.langevin(th0, org.C, rng, ph.ep_burn_in + ph.ep_samples * ph.ep_stride, ph, cue,
                         np.ones_like(cue, dtype=bool), burn_in=ph.ep_burn_in, samples=ph.ep_samples, stride=ph.ep_stride)
    L = smp[:, :, om.L]                                                    # (S, B, 16)
    U = np.stack([np.mean(np.sum(1 - np.cos(L - codes[o]), axis=2) / 16, axis=0) for o in range(codes.shape[0])], axis=1)
    # the DECODER's own loss: global-phase-invariant code score (mouth), averaged over the free samples
    D = np.stack([np.mean(np.abs(np.mean(np.exp(1j * (L - codes[o])), axis=2)), axis=0) for o in range(codes.shape[0])], axis=1)
    sh = lambda X: X.reshape(len(cues), REPS, codes.shape[0]).transpose(0, 2, 1)
    return -sh(U), sh(D)                                                    # (cues, outcomes, reps), higher = closer


def checkpoint(org, world, seed):
    acc, ans = g3.evaluate(org, world, "A")
    cues_rep = [c for c in world.cues("A") for _ in range(g3.EVAL_REPS)]
    T, D = lr_table(org, world, seed)
    return {"I_beh": M.mi_bits(cues_rep, ans), "LR_int": M.ssc_int(-T, seed),   # ssc_int expects energies (lower=pref)
            "LRdec_int": M.ssc_int(-D, seed)}


def job(args):
    body, arm, seed = args
    cfg = json.load(open(os.path.join(M.V03, "artifacts", "v03_registered", "result.json")))["config"]
    world = g3.make_world(seed)
    wrong = dataclasses.replace(world, rule={c: (r + 1) % 4 for c, r in world.rule.items()})
    learner = M.make(arm, cfg)
    org = om.Organism.grow(g3.make_body(body, cfg["init_scale"]), structure_seed=[seed, 101], rng_seed=[seed, 202, 0])
    rng = np.random.default_rng([seed, 7])
    pre = checkpoint(org, world, seed)
    for _ in range(cfg["episodes_per_cue"] // g3.BLOCK):
        g3.train_block(learner, org, wrong if arm == "wrongmap" else world, "A", rng, g3.BLOCK)
    return {"body": body, "arm": arm, "seed": seed, "pre": pre, "post": checkpoint(org, world, seed)}


if __name__ == "__main__":
    arms = "native wrongmap shuffled frozen hebb0.001 hebb0.01 wp0.5_0.05 wpnull2_0.05 rh2".split()
    jobs = [(b, a, s) for s in (101, 102) for a in arms for b in g3.BODIES]
    rows = []
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "4"))) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r); json.dump(rows, open(os.path.join(HERE, OUTNAME), "w"), indent=1)
    G = {(r["body"], r["arm"], r["seed"]): r for r in json.load(open(os.path.join(HERE, "gibbs_capital.json")))}
    d = lambda r, k: r["post"][k] - r["pre"][k]
    nat = np.mean([d(r, "LR_int") for r in rows if r["arm"] == "native"])
    natD = np.mean([d(r, "LRdec_int") for r in rows if r["arm"] == "native"])
    natF = np.mean([d(G[(r["body"], r["arm"], r["seed"])], "SSC_F") for r in rows if r["arm"] == "native"])
    print(f"{'arm':13s} {'dI_beh':>7s} {'dLR_int':>8s} {'dLRdec':>8s} {'dSSC_F':>8s}")
    for a in arms:
        R = [r for r in rows if r["arm"] == a]
        print(f"{a:13s} {np.mean([d(r,'I_beh') for r in R]):+7.3f} {np.mean([d(r,'LR_int') for r in R]):+8.4f} {np.mean([d(r,'LRdec_int') for r in R]):+8.4f} {np.mean([d(G[(r['body'],r['arm'],r['seed'])],'SSC_F') for r in R]):+8.3f}")
    bad = [r for r in rows if r["arm"] not in ("native", "wrongmap") and d(r, "I_beh") < 0.1]
    rk = lambda x: np.argsort(np.argsort(x))
    nonep = [r for r in rows if r["arm"] not in ("native", "wrongmap", "shuffled")]
    print("false positives (>25% of native rise, dI_beh<0.1): LR_int", sum(d(r, "LR_int") > 0.25 * nat for r in bad), "/", len(bad),
          "| LRdec_int", sum(d(r, "LRdec_int") > 0.25 * natD for r in bad), "/", len(bad),
          "| SSC_F", sum(d(G[(r["body"], r["arm"], r["seed"])], "SSC_F") > 0.25 * natF for r in bad), "/", len(bad))
    for lab, sel in (("all", rows), ("non-EP+frozen", nonep)):
        x = [d(r, "I_beh") for r in sel]
        for k in ("LR_int", "LRdec_int"):
            y = [d(r, k) for r in sel]
            print(lab, f"rho(dI_beh, d{k}) =", round(float(np.corrcoef(rk(x), rk(y))[0, 1]), 2), "n =", len(sel))

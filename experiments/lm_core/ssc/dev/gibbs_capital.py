#!/usr/bin/env python3
"""Meter dev G (dev seeds; NOT registered): Gibbs channel capital from conditional FREE energies.

M series result: clamped-ENERGY tables (SSC, SSC_int) track behaviour under EP only; non-EP learners raise them without
behaviour. Hypothesis (Law B): the missing piece is entropy. Replace the clamped energy E(c, o) with the conditional
free energy of steering the mouth to outcome o, by thermodynamic integration along the nudge (Hellmann-Feynman,
canon HellmannFeynman.lean / FiniteTempEP.lean):
    total energy E_b(theta) = E(theta) + b U_o(theta),  U_o = sum_L (1 - cos(theta_L - code_o)) / 16,
    dF/db = <U_o>_b   =>   DF(c, o) = F(c, o, b_max) - F(c, 0) = integral_0^b_max <U_o>_b db
(cue soft-clamped as in every v0.3 settle; T = 1 / beta of the organism). F(c, 0) is common to all o, so DF
differences across outcomes are free-energy differences of pinning the mouth at each code: they include the hidden
and sensory ENTROPY that the clamped-energy table omits. Statistics:
  I_G       mutual information (bits) of the Gibbs channel p_G(o | c) proportional to exp(-beta DF(c, o)), uniform cues
  SSC_F     label-free interaction gap on DF (double-centred, split-half over reps; as SSC_int but free energies)
compared with I_beh (behavioural cue -> answer information) at pre and post, across the M-series learners (EP family,
nulls, the five non-EP learners that fooled SSC_int)."""
import os, sys, json, math, time
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_v, "1")
import dataclasses
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import m_series as M  # noqa: E402  (learners, I_beh, split-half helpers, v0.3 imports)
om, g3, S = M.om, M.g3, M.S

B_GRID = np.concatenate([[0.0], np.geomspace(0.25, 96.0, 13)])   # 96 = SSC's nudge (16 x clamp)
REPS = 4
OUT = os.path.join(HERE, "gibbs_capital.json")


def langevin_b(theta0, C, rng, steps, phys, cue, cue_mask, target, nudge, burn_in, samples, stride):
    """om.langevin with a PER-CHAIN nudge vector (B,); otherwise identical."""
    theta = np.array(theta0, dtype=np.float64, copy=True)
    B, N = theta.shape
    scale = math.sqrt(2.0 * phys.dt / phys.beta)
    nb = nudge[:, None]
    U = np.zeros(B); cnt = 0
    for step in range(1, steps + 1):
        f = om.drift(theta, C)
        f[:, om.P] += phys.clamp_strength * np.where(cue_mask, np.sin(cue - theta[:, om.P]), 0.0)
        f[:, om.L] -= nb * np.sin(theta[:, om.L] - target) / 16.0
        theta = om.wrap(theta + phys.dt * f + scale * rng.standard_normal((B, N)))
        if step > burn_in and (step - burn_in) % stride == 0 and cnt < samples:
            U += np.sum(1.0 - np.cos(theta[:, om.L] - target), axis=1) / 16.0; cnt += 1
    return U / cnt


def free_energy_table(org, world, seed):
    """DF[c, o, rep] by trapezoid integration of <U>_b over B_GRID (common random numbers [seed, 64])."""
    rng = np.random.default_rng([seed, 64])
    cues = world.cues("A"); n_out = world.outcome_codes.shape[0]; nb = len(B_GRID)
    who = [(i, o, r, k) for i, c in enumerate(cues) for o in range(n_out) for r in range(REPS) for k in range(nb)]
    cue = np.array([world.cue_codes[cues[i]] for i, _, _, _ in who])
    tgt = np.array([world.outcome_codes[o] for _, o, _, _ in who])
    b = np.array([B_GRID[k] for _, _, _, k in who])
    th0 = rng.uniform(-np.pi, np.pi, (len(who), org.N))
    ph = org.phys
    U = langevin_b(th0, org.C, rng, ph.ep_burn_in + ph.ep_samples * ph.ep_stride, ph, cue,
                   np.ones_like(cue, dtype=bool), tgt, b, ph.ep_burn_in, ph.ep_samples, ph.ep_stride)
    U = U.reshape(len(cues), n_out, REPS, nb)
    DF = np.trapezoid(U, B_GRID, axis=3) if hasattr(np, "trapezoid") else np.trapz(U, B_GRID, axis=3)
    return cues, DF


def gibbs_mi(DF_mean, beta):
    z = -beta * (DF_mean - DF_mean.min(axis=1, keepdims=True))
    p = np.exp(z); p /= p.sum(axis=1, keepdims=True)
    pc = 1.0 / p.shape[0]; po = p.mean(axis=0)
    with np.errstate(divide="ignore", invalid="ignore"):
        t = np.where(p > 0, p * np.log2(p / po[None, :]), 0.0)
    return float(pc * t.sum())


def checkpoint(org, world, seed):
    acc, ans = g3.evaluate(org, world, "A")
    cues_rep = [c for c in world.cues("A") for _ in range(g3.EVAL_REPS)]
    cues, DF = free_energy_table(org, world, seed)
    m = DF.mean(axis=2)
    return {"acc_true": acc, "I_beh": M.mi_bits(cues_rep, ans), "I_G": gibbs_mi(m, org.phys.beta),
            "SSC_F": M.ssc_int(DF, seed), "DF_spread": float(np.mean(m.max(axis=1) - m.min(axis=1))),
            "mass": float(np.abs(org.C)[org.mask].sum() / 2), "DF": DF.round(5).tolist()}


def job(args):
    body_name, arm, seed = args
    cfg = json.load(open(os.path.join(M.V03, "artifacts", "v03_registered", "result.json")))["config"]
    world = g3.make_world(seed)
    wrong = dataclasses.replace(world, rule={c: (r + 1) % 4 for c, r in world.rule.items()})
    train_world = wrong if arm == "wrongmap" else world
    learner = M.make(arm, cfg)
    org = om.Organism.grow(g3.make_body(body_name, cfg["init_scale"]), structure_seed=[seed, 101], rng_seed=[seed, 202, 0])
    rng = np.random.default_rng([seed, 7])
    t0 = time.time()
    pre = checkpoint(org, world, seed)
    for _ in range(cfg["episodes_per_cue"] // g3.BLOCK):
        g3.train_block(learner, org, train_world, "A", rng, g3.BLOCK)
    post = checkpoint(org, world, seed)
    return {"body": body_name, "arm": arm, "seed": seed, "secs": round(time.time() - t0, 1), "pre": pre, "post": post}


if __name__ == "__main__":
    arms = os.environ.get("ARMS", "native wrongmap shuffled frozen hebb0.001 hebb0.01 wp0.5_0.05 wpnull2_0.05 rh2").split()
    seeds = [int(s) for s in os.environ.get("SEEDS", "101 102").split()]
    bodies = os.environ.get("BODIES", " ".join(g3.BODIES)).split()
    out = os.environ.get("OUT", OUT)
    jobs = [(b, a, s) for s in seeds for a in arms for b in bodies]
    rows = []
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "6"))) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r); a, z = r["pre"], r["post"]
            print(f"{r['body']:13s} {r['arm']:13s} s{r['seed']} {r['secs']:6.0f}s | I_beh {a['I_beh']:.2f}->{z['I_beh']:.2f} |"
                  f" I_G {a['I_G']:.2f}->{z['I_G']:.2f} | SSC_F {a['SSC_F']:+.3f}->{z['SSC_F']:+.3f} | DFspread {z['DF_spread']:.3f}", flush=True)
            json.dump(rows, open(out, "w"), indent=1)

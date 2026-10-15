#!/usr/bin/env python3
"""Registered SSC controls (implementation of record; frozen with PREREG_CONTROLS.md). Controls that would remove the SSC Decision's P2-1 narrowing (SSC a near-built-in readout of EP).
v0.3 organism, set A only, registered config (eta, episodes per cue, init scale). Arms per (body, seed):
  native    EP on the true rule (as registered)
  wrongmap  EP on a FIXED permuted rule rule'(c) = (rule(c) + 1) mod 4: learns a wrong mapping consistently
  hebb      clamped Hebbian on the true rule (not EP): clamp cue on P, drive the consequence on L at 16x clamp, settle,
            C += eta_h * <z z^H> - eta_h * decay * C, projected (no free phase, no contrast)
  frozen    no learning
Reported at pre and after A: accuracy vs the true rule and vs rule', SSC vs the true rule (ssc.ssc_v03) and vs rule'.
Prediction: SSC_true rises for native and hebb, FALLS for wrongmap while SSC_wrong rises; frozen constant."""
import os, sys, json, dataclasses
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_v, "1")
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
V03 = os.path.join(HERE, "..", "nursery_gate_v0", "v03")
sys.path.insert(0, V03); sys.path.insert(1, HERE)
import numpy as np
import gate as g3
import organism as om
from learners import EPShared, STEPS
import ssc as S

ETA_H = 0.01


class HebbClamp(EPShared):
    def episode(self, org, cue_idx, cue, mask, consequence, world):
        B, phys = self.reps, org.phys
        cue_b, mask_b = np.repeat(cue, B, axis=0), np.repeat(mask, B, axis=0)
        tgt = np.repeat(consequence[None, :], B, axis=0)
        theta0 = om.wrap(org.rng.standard_normal((B, org.N)))
        _, s = om.langevin(theta0, org.C, org.rng, STEPS, phys, cue_b, mask_b, tgt, 16.0 * phys.clamp_strength,
                           phys.ep_burn_in, phys.ep_samples, phys.ep_stride)
        mom = om.pair_moments(s)
        if not org.body.hermitian:
            mom = np.real(mom)
        org.C = om.project(org.C + ETA_H * mom - ETA_H * self.decay * org.C, org.mask, org.body.hermitian, phys.entry_cap)


def job(args):
    body_name, arm, seed = args
    reg = json.load(open(os.path.join(V03, "artifacts", "v03_registered", "result.json"))); cfg = reg["config"]
    world = g3.make_world(seed)
    wrong = dataclasses.replace(world, rule={c: (r + 1) % 4 for c, r in world.rule.items()})
    train_world = wrong if arm == "wrongmap" else world
    if arm == "hebb":
        learner = HebbClamp(eta=cfg["eta"])
    else:
        learner = EPShared(eta=cfg["eta"], frozen=(arm == "frozen"))
    org = om.Organism.grow(g3.make_body(body_name, cfg["init_scale"]), structure_seed=[seed, 101], rng_seed=[seed, 202, 0])
    rng = np.random.default_rng([seed, 7])
    out = {"body": body_name, "arm": arm, "seed": seed}
    for lab in ("pre", "post"):
        if lab == "post":
            for _ in range(cfg["episodes_per_cue"] // g3.BLOCK):
                g3.train_block(learner, org, train_world, "A", rng, g3.BLOCK)
        out[f"acc_true_{lab}"] = g3.evaluate(org, world, "A")[0]
        out[f"acc_wrong_{lab}"] = g3.evaluate(org, wrong, "A")[0]
        out[f"ssc_true_{lab}"] = S.ssc_v03(org, world, seed, om)["SSC"]
        out[f"ssc_wrong_{lab}"] = S.ssc_v03(org, wrong, seed, om)["SSC"]
    return out


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="+", default=[1, 2, 3, 4, 5])
    ap.add_argument("--bodies", nargs="+", default=list(g3.BODIES))
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    jobs = [(b, arm, s) for s in a.seeds for b in a.bodies for arm in ("native", "wrongmap", "hebb", "frozen")]
    rows = []
    with mp.get_context("spawn").Pool(a.workers) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r); print(json.dumps(r), flush=True)
    rows.sort(key=lambda r: (r["seed"], r["body"], r["arm"]))
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    json.dump({"rows": rows, "eta_h": ETA_H}, open(a.out, "w"), indent=1, sort_keys=True)

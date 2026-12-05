#!/usr/bin/env python3
"""Meter dev K (dev): is behaviour KINETIC rather than thermodynamic? After training (identical to the M series by
seed), evaluate the label-free behavioural information I_beh with free settles of 1x, 4x and 16x the organism's
query_steps (same evaluation presentations and noise streams as g3.evaluate). If non-EP learners carved free-energy
structure that 800-step settles never reach, their I_beh should rise with settle length while EP's stays put."""
import os, sys, json, time
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_v, "1")
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import m_series as M  # noqa: E402
om, g3 = M.om, M.g3
MULTS = (1, 4, 16)


def evaluate_steps(org, world, steps):
    rng = np.random.default_rng([g3.EVAL_SEED, 0]); dyn = np.random.default_rng([g3.EVAL_SEED, 2, 0])
    cues, masks, truth, ids = [], [], [], []
    for c in world.cues("A"):
        n, m = world.present(c, rng, g3.EVAL_REPS)
        cues.append(n); masks.append(m); truth += [world.rule[c]] * g3.EVAL_REPS; ids += [c] * g3.EVAL_REPS
    cue, mask = np.concatenate(cues), np.concatenate(masks)
    th0 = om.wrap(dyn.standard_normal((cue.shape[0], org.N)))
    fin, _ = om.langevin(th0, org.C, dyn, steps, org.phys, cue, mask)
    ans = om.decode(fin[:, om.L], world.outcome_codes)
    return float(np.mean(ans == np.array(truth))), M.mi_bits(ids, ans)


def job(args):
    body, arm, seed = args
    cfg = json.load(open(os.path.join(M.V03, "artifacts", "v03_registered", "result.json")))["config"]
    world = g3.make_world(seed)
    import dataclasses
    wrong = dataclasses.replace(world, rule={c: (r + 1) % 4 for c, r in world.rule.items()})
    learner = M.make(arm, cfg)
    org = om.Organism.grow(g3.make_body(body, cfg["init_scale"]), structure_seed=[seed, 101], rng_seed=[seed, 202, 0])
    rng = np.random.default_rng([seed, 7])
    for _ in range(cfg["episodes_per_cue"] // g3.BLOCK):
        g3.train_block(learner, org, wrong if arm == "wrongmap" else world, "A", rng, g3.BLOCK)
    t0 = time.time()
    res = {m: evaluate_steps(org, world, m * org.phys.query_steps) for m in MULTS}
    return {"body": body, "arm": arm, "seed": seed, "secs": round(time.time() - t0, 1),
            "acc": {m: res[m][0] for m in MULTS}, "I_beh": {m: res[m][1] for m in MULTS}}


if __name__ == "__main__":
    arms = os.environ.get("ARMS", "native hebb0.001 hebb0.01 wp0.5_0.05 rh2 frozen").split()
    seeds = [int(s) for s in os.environ.get("SEEDS", "101").split()]
    jobs = [(b, a, s) for s in seeds for a in arms for b in g3.BODIES]
    rows = []
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "6"))) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r)
            print(f"{r['body']:13s} {r['arm']:11s} s{r['seed']} | I_beh x1/x4/x16 " + " ".join(f"{r['I_beh'][m]:.2f}" for m in MULTS)
                  + " | acc " + " ".join(f"{r['acc'][m]:.2f}" for m in MULTS), flush=True)
            json.dump(rows, open(os.path.join(HERE, "kinetic_probe.json"), "w"), indent=1)

#!/usr/bin/env python3
"""v0.9 dev probe D10 (dev seeds 101-104): does a STIFF CUE CLAMP lift the organism when it TRAINS that way?
C1-C4 (law_c*.py): the organ T can represent 24 cues at ~0.91, and an implanted optimal T reaches it in the real
organism only when the EAR clamp on P is stiff enough to resist the organ's reciprocal back-action (clamp x16: 0.98 at
12 cues, 0.91 at 24; W1's clamp x1: 0.60 / 0.49). Here the organism LEARNS with the stiff clamp (training, sleep and
evaluation settles all use it):
  v08x16   v0.8 two-system candidate (ChurnV09 none; regression to D5 fixed16 at x1), clamp x16
  v06x1    v0.6 single-system organ learner (RewardSegEP, online EP on C and T), W1 clamp
  v06x16   the same, clamp x16
Baselines at x1 for v0.8 come from D5/D9 (ladder) and D8 (G1/G2, x1 values). Every evaluation also records the
ORGAN-ONLY accuracy on the same presentations (registers quenched)."""
import dataclasses, json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import probe_d6_churn as D6  # noqa: E402
from organism_w1 import L, decode, init_state, langevin  # noqa: E402
P = D6.P
ARMS = {"v08x16": ("v08", 16), "v06x1": ("v06", 1), "v06x16": ("v06", 16)}
_SIDE = []


def make_build(name):
    kind, m = ARMS[name]
    def build(arm, role, seed, tag):
        if kind == "v08":
            org, lr = D6.make_build("none")(arm, role, seed, tag)
        else:
            org, lr = P.G2.build("v06-organ", role, seed, tag)
        if m != 1:
            org.phys = dataclasses.replace(org.phys, clamp_strength=org.phys.clamp_strength * m)
        return org, lr
    return build


def organ_eval(learner, org, world, which, key):
    rng = np.random.default_rng([P.G.EVAL_SEED, key]); dyn = np.random.default_rng([P.G.EVAL_SEED, 2, key])
    cues, masks, truth = [], [], []
    for c in world.cues(which):
        n, m = world.present(c, rng, P.G.EVAL_REPS); cues.append(n); masks.append(m); truth += [world.rule[c]] * P.G.EVAL_REPS
    cue, mask = np.concatenate(cues), np.concatenate(masks)
    q = np.zeros(org.N); q[org.body.hidden] -= getattr(learner, "quench", 4.0)
    w, _ = langevin(init_state(dyn, cue.shape[0], org.N), org, dyn, org.phys.query_steps, cue, mask, mu_extra=q)
    return float(np.mean(decode(w[:, L], world.action_codes) == np.array(truth)))


def evaluate(learner, org, world, which, key=0):
    base = D6.evaluate(learner, org, world, which, key)
    _SIDE.append({"which": which, "key": key, "acc": base[0], "organ": organ_eval(learner, org, world, which, key)})
    return base


def job(args):
    name, suite, seed = args
    P.G.build, P.G.evaluate = make_build(name), evaluate
    P.G.ARMS["d10-" + name] = dict(kind="osc", triad=True, roles=("native",))
    del _SIDE[:]
    t0 = time.time()
    if suite == "ladder":
        out = P.G.suite_ladder("d10-" + name, "native", seed, P.G.CFG["per_cue"])
    else:
        out = P.G.suite_factor("d10-" + name, "native", seed, P.G.CFG["per_cue"], suite)
    return {"arm": name, "suite": suite, "seed": seed, "secs": round(time.time() - t0, 1), "out": out, "side": list(_SIDE)}


if __name__ == "__main__":
    seeds = [int(s) for s in os.environ.get("SEEDS", "101 102 103 104").split()]
    arms = os.environ.get("ARMS", " ".join(ARMS)).split()
    jobs = [(a, s, seed) for s in ("ladder", "G2", "G1") for seed in seeds for a in arms]
    rows = []
    out = os.path.join(HERE, "artifacts", "dev", "probe_d10_clamp.json")
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "8"))) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r)
            print(json.dumps({"arm": r["arm"], "suite": r["suite"], "seed": r["seed"], "secs": r["secs"],
                              "side": [(e["which"], e["key"], round(e["acc"], 3), round(e["organ"], 3)) for e in r["side"]]}), flush=True)
            json.dump(rows, open(out, "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))

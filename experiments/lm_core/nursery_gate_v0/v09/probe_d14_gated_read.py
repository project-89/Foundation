#!/usr/bin/env python3
"""v0.9.1 dev probe D14 (dev seeds 101-104, full budget 96 per cue): the v0.9 candidate (v0.8 learner, clamp x16)
read two ways at EVERY evaluation on the same trained state: v0.9's "organ" read (hidden quenched by mu_extra -4) and
the GATED organ read (every coupling touching the hidden/register layer disconnected for the read; T6: the quenched
registers leak at |w| ~ 0.3). Suites G2, G1, bandit, ladder. The returned (harness) value is the v0.9 organ read, so
training and the reported suite values match v0.9; the gated read is recorded on the side."""
import json, os, sys, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import gate_v09 as GV  # noqa: E402
from organism_w1 import L, decode, init_state, langevin  # noqa: E402
G = GV.G
_SIDE = []


def gated_read(learner, org, world, which, key):
    rng = np.random.default_rng([G.EVAL_SEED, key]); dyn = np.random.default_rng([G.EVAL_SEED, 2, key])
    cues, masks, truth = [], [], []
    for c in world.cues(which):
        n, m = world.present(c, rng, G.EVAL_REPS); cues.append(n); masks.append(m); truth += [world.rule[c]] * G.EVAL_REPS
    cue, mask = np.concatenate(cues), np.concatenate(masks)
    H = np.arange(org.N)[org.body.hidden]
    q = np.zeros(org.N); q[H] -= learner.quench
    C0 = org.C; C = org.C.copy(); C[H, :] = 0; C[:, H] = 0; org.C = C
    try:
        w, _ = langevin(init_state(dyn, cue.shape[0], org.N), org, dyn, org.phys.query_steps, cue, mask, mu_extra=q)
    finally:
        org.C = C0
    return float(np.mean(decode(w[:, L], world.action_codes) == np.array(truth)))


_EVAL = G.evaluate


def evaluate(learner, org, world, which, key=0):
    base = _EVAL(learner, org, world, which, key)
    _SIDE.append({"which": which, "key": key, "organ": base[0], "gated": gated_read(learner, org, world, which, key)})
    return base


def job(args):
    suite, seed = args
    G.evaluate = evaluate
    del _SIDE[:]
    t0 = time.time()
    if suite == "ladder":
        out = G.suite_ladder(GV.CAND, "native", seed, G.CFG["per_cue"])
    elif suite == "bandit":
        out = G.suite_bandit(GV.CAND, "native", seed, G.CFG["per_cue"])
    else:
        out = G.suite_factor(GV.CAND, "native", seed, G.CFG["per_cue"], suite)
    return {"suite": suite, "seed": seed, "secs": round(time.time() - t0, 1), "out": out, "side": list(_SIDE)}


if __name__ == "__main__":
    jobs = [(s, seed) for s in ("G2", "G1", "ladder", "bandit") for seed in (101, 102, 103, 104)]
    rows = []
    out = os.path.join(HERE, "artifacts", "dev", "probe_d14_gated_read.json")
    with mp.get_context("spawn").Pool(int(os.environ.get("POOL", "8"))) as pool:
        for r in pool.imap_unordered(job, jobs):
            rows.append(r)
            print(json.dumps({"suite": r["suite"], "seed": r["seed"], "secs": r["secs"],
                              "side": [(e["which"], e["key"], round(e["organ"], 3), round(e["gated"], 3)) for e in r["side"]]}), flush=True)
            json.dump(rows, open(out, "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))

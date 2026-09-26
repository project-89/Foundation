"""v0.5 dev diagnostic 10 (seeds 101-102): canon segregated gated registers vs its hostile controls. Unregistered."""
import json, multiprocessing as mp, os, sys
V = os.path.expanduser("~/workspace/foundation-nursery-v05/experiments/lm_core/nursery_gate_v0/v05")
sys.path.insert(0, V); sys.path.insert(1, os.path.dirname(V))
import numpy as np
from learners import SegregatedEP
from organism import L, Body, Organism, decode
from world import make_world

def evaluate(org, w, which, reps=24):
    k = 0 if which == "A" else 1
    rng = np.random.default_rng([424242, k]); dyn = np.random.default_rng([424242, 2, k])
    cues, masks, truth = [], [], []
    for c in w.cues(which):
        n, m = w.present(c, rng, reps); cues.append(n); masks.append(m); truth += [w.rule[c]] * reps
    fin = org.settle(np.concatenate(cues), np.concatenate(masks), rng=dyn)
    ok = decode(fin[:, L], w.outcome_codes) == np.array(truth)
    return float(ok.mean()), [round(float(ok[i*reps:(i+1)*reps].mean()), 2) for i in range(6)]

CONFIGS = {
  "seg R16 k3":      dict(nh=32, mods=16, k=3,  hold=True,  lam=1.0),
  "seg R16 k6":      dict(nh=32, mods=16, k=6,  hold=True,  lam=1.0),
  "seg R24 k3":      dict(nh=48, mods=24, k=3,  hold=True,  lam=1.0),
  "seg R24 k6":      dict(nh=48, mods=24, k=6,  hold=True,  lam=1.0),
  "NO-HOLD R24":     dict(nh=48, mods=24, k=3,  hold=False, lam=1.0),
  "SHARED-read R24": dict(nh=48, mods=24, k=3,  hold=True,  lam=0.0),
}

def job(a):
    name, seed = a; c = CONFIGS[name]; w = make_world(seed)
    org = Organism.grow(Body(n_hidden=c["nh"], mu_h=-0.2, g_h=1.0, s6_h=1.0, lam=c["lam"], init_ph=0.3, modules=c["mods"]), [seed, 101], [seed, 202, 0])
    lr = SegregatedEP(eta=0.05, nu=1.0, eta_rf=0.5, hold=c["hold"], commit_streak=c["k"])
    rng = np.random.default_rng([seed, 7]); res = {}
    for cs in ("A", "B"):
        order = [x for x in w.cues(cs) for _ in range(96)]; rng.shuffle(order)
        for x in order:
            n, m = w.present(x, rng, 1); lr.episode(org, x, n, m, w.consequence(x), w)
        if cs == "A":
            res["A"], res["A_per_cue"] = evaluate(org, w, "A"); nA = len(lr.log)
    res["B"], _ = evaluate(org, w, "B"); res["A_after_B"], res["A_per_cue_after_B"] = evaluate(org, w, "A")
    logA, logB = lr.log[:nA], lr.log[nA:]
    tgtA = {c: sorted({x[2] for x in logA if x[0] == c and x[1] == 1}) for c in range(6)}
    tgtB = {c: sorted({x[2] for x in logB if x[0] == c and x[1] == 1}) for c in range(6, 12)}
    return dict(cfg=name, seed=seed, **{k: (round(v, 3) if isinstance(v, float) else v) for k, v in res.items()},
                committed=int(lr.committed.sum()) if lr.committed is not None else 0,
                writes_A=sum(x[1] for x in logA), writes_B=sum(x[1] for x in logB),
                novelty_B=sum(1 for x in logB if x[3] == 1), blocked=sum(1 for x in lr.log if x[3] == -1),
                write_regs_A=tgtA, write_regs_B=tgtB)

if __name__ == "__main__":
    jobs = [(n, s) for n in CONFIGS for s in (101, 102)]
    with mp.get_context("spawn").Pool(8) as p:
        for r in p.imap_unordered(job, jobs):
            print(json.dumps(r), flush=True)

"""Dev diagnostic (seeds 101-102, A only): can ANY hidden-route configuration learn A? Unregistered, creditless."""
import json, multiprocessing as mp, os, sys
V = os.path.expanduser("~/workspace/foundation-nursery-v04/experiments/lm_core/nursery_gate_v0/v04")
sys.path.insert(0, V); sys.path.insert(1, os.path.dirname(V))
import numpy as np
from gate import evaluate, train_block
from learners import GatedEP
from organism import Body, Organism
from world import make_world

CONFIGS = {
 "oracle nu3":          dict(addr="oracle_segregated", mm=True,  nu=3.0,  ph=-1.0),
 "oracle nu10":         dict(addr="oracle_segregated", mm=True,  nu=10.0, ph=-1.0),
 "oracle PH1 nu0.1":    dict(addr="oracle_segregated", mm=True,  nu=0.1,  ph=1.0),
 "oracle PH1 nu1":      dict(addr="oracle_segregated", mm=True,  nu=1.0,  ph=1.0),
 "oracle PH1 nu3":      dict(addr="oracle_segregated", mm=True,  nu=3.0,  ph=1.0),
 "ungated PH1 nu1":     dict(addr="none",              mm=False, nu=1.0,  ph=1.0),
 "ungated PH1 nu3":     dict(addr="none",              mm=False, nu=3.0,  ph=1.0),
 "native PH1 nu1":      dict(addr="native",            mm=True,  nu=1.0,  ph=1.0),
}

def job(a):
    name, seed = a; c = CONFIGS[name]
    w = make_world(seed)
    org = Organism.grow(Body(n_hidden=32, modules=4, hermitian=True, direct_pl=False, init_scale=0.1, intra_init=0.0,
                             init_ph=c["ph"]), [seed, 101], [seed, 202, 0])
    lr = GatedEP(address=c["addr"], mismatch=c["mm"], eta=0.05, nu=c["nu"])
    rng = np.random.default_rng([seed, 7]); curve = []
    for b in range(6):
        train_block(lr, org, w, "A", rng, 16)
        curve.append(round(evaluate(org, w, "A")[0], 3))
    A = np.abs(org.C); H = slice(32, 64)
    return name, seed, curve, round(float(A[0:16, H].mean()), 3), round(float(A[H, 16:32].mean()), 3)

if __name__ == "__main__":
    jobs = [(n, s) for n in CONFIGS for s in (101, 102)]
    with mp.get_context("spawn").Pool(8) as p:
        for name, seed, curve, ph, hl in p.imap_unordered(job, jobs):
            print(json.dumps({"cfg": name, "seed": seed, "A_curve": curve, "PH": ph, "HL": hl}), flush=True)

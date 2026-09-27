"""Dev diagnostic 3 (seeds 101-102, A then B): silent-init readout (H-L start at 0), strong random P-H, gated vs
ungated, eta. Unregistered, creditless."""
import json, multiprocessing as mp, os, sys
V = os.path.expanduser("~/workspace/foundation-nursery-v04/experiments/lm_core/nursery_gate_v0/v04")
sys.path.insert(0, V); sys.path.insert(1, os.path.dirname(V))
import numpy as np
from gate import evaluate, train_block
from learners import GatedEP
from organism import Body, Organism
from world import make_world

CONFIGS = {
 "ungated eta.05":        dict(addr="none", mm=False, eta=0.05),
 "ungated eta.2":         dict(addr="none", mm=False, eta=0.2),
 "oracle eta.2":          dict(addr="oracle_segregated", mm=False, eta=0.2),
 "oracle eta.2 mm":       dict(addr="oracle_segregated", mm=True, eta=0.2),
 "native eta.2":          dict(addr="native", mm=False, eta=0.2),
 "native eta.2 mm":       dict(addr="native", mm=True, eta=0.2),
 "native eta.5 mm":       dict(addr="native", mm=True, eta=0.5),
 "oracle eta.5 mm":       dict(addr="oracle_segregated", mm=True, eta=0.5),
}

def job(a):
    name, seed = a; c = CONFIGS[name]
    w = make_world(seed)
    org = Organism.grow(Body(n_hidden=32, modules=4, hermitian=True, direct_pl=False, init_scale=0.0, intra_init=0.0,
                             init_ph=1.0), [seed, 101], [seed, 202, 0])
    lr = GatedEP(address=c["addr"], mismatch=c["mm"], eta=c["eta"], nu=1.0)
    rng = np.random.default_rng([seed, 7])
    train_block(lr, org, w, "A", rng, 96); A = evaluate(org, w, "A")[0]
    train_block(lr, org, w, "B", rng, 96); B = evaluate(org, w, "B")[0]; AB = evaluate(org, w, "A")[0]
    mods = sorted({m for _, m, _ in lr.log})
    return name, seed, round(A, 3), round(B, 3), round(AB, 3), round(float(np.abs(org.C[32:64, 16:32]).mean()), 3), mods

if __name__ == "__main__":
    jobs = [(n, s) for n in CONFIGS for s in (101, 102)]
    with mp.get_context("spawn").Pool(8) as p:
        for name, seed, A, B, AB, hl, mods in p.imap_unordered(job, jobs):
            print(json.dumps({"cfg": name, "seed": seed, "A": A, "B": B, "A_after_B": AB, "HL": hl, "modules_used": mods}), flush=True)

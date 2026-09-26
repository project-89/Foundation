"""Dev diagnostic 5 (seeds 101-102, A then B): ENGINEERED read+write gating (DIAGNOSTIC ONLY, non-native).
Only the addressed module is coupled to L during that cue's episode phases AND its queries; other modules' H-L
bonds are switched off. Tests whether read-side crosstalk is what defeats write gating. Unregistered, creditless."""
import json, multiprocessing as mp, os, sys
V = os.path.expanduser("~/workspace/foundation-nursery-v04/experiments/lm_core/nursery_gate_v0/v04")
sys.path.insert(0, V); sys.path.insert(1, os.path.dirname(V))
import numpy as np
from gate import train_block
from learners import GatedEP
from organism import L, Body, Organism, decode, project

class ReadGated(GatedEP):
    """Oracle address; the episode physics runs on C with every non-addressed module's H-L bonds removed."""
    def episode(self, org, cue_idx, cue, mask, consequence, world):
        m = int(cue_idx // 3) % 4
        full = org.C
        org.C = read_gate(full, m)
        try:
            before = org.C.copy()
            super().episode(org, cue_idx, cue, mask, consequence, world)
            delta = org.C - before
        finally:
            org.C = project(full + delta, org.mask, True, org.phys.entry_cap)

def read_gate(C, m):
    Cg = C.copy()
    for k in range(4):
        if k != m:
            hk = slice(32 + 8 * k, 40 + 8 * k)
            Cg[hk, 16:32] = 0
            Cg[16:32, hk] = 0
    return Cg

def eval_gated(org, world, which, gate, reps=24):
    k = 0 if which == "A" else 1
    rng = np.random.default_rng([424242, k]); dyn = np.random.default_rng([424242, 2, k]); ok = []
    for c in world.cues(which):
        n, m = world.present(c, rng, reps)
        C = read_gate(org.C, int(c // 3) % 4) if gate else org.C
        full = org.C; org.C = C
        got = decode(org.settle(n, m, rng=dyn)[:, L], world.outcome_codes)
        org.C = full
        ok.extend(got == world.rule[c])
    return float(np.mean(ok))

from world import make_world
CONFIGS = {"readgated eta.2 mm": dict(eta=0.2, mm=True), "readgated eta.2": dict(eta=0.2, mm=False),
           "readgated eta.05": dict(eta=0.05, mm=False)}

def job(a):
    name, seed = a; c = CONFIGS[name]; w = make_world(seed)
    org = Organism.grow(Body(n_hidden=32, modules=4, hermitian=True, direct_pl=False, init_scale=0.0, intra_init=0.0,
                             init_ph=1.0), [seed, 101], [seed, 202, 0])
    lr = ReadGated(address="oracle_segregated", mismatch=c["mm"], eta=c["eta"], nu=1.0, write_ll=True)
    rng = np.random.default_rng([seed, 7])
    train_block(lr, org, w, "A", rng, 96); A = eval_gated(org, w, "A", True)
    train_block(lr, org, w, "B", rng, 96)
    return name, seed, round(A, 3), round(eval_gated(org, w, "B", True), 3), round(eval_gated(org, w, "A", True), 3), round(eval_gated(org, w, "A", False), 3)

if __name__ == "__main__":
    jobs = [(n, s) for n in CONFIGS for s in (101, 102)]
    with mp.get_context("spawn").Pool(6) as p:
        for name, seed, A, B, AB, AB_ungated_read in p.imap_unordered(job, jobs):
            print(json.dumps({"cfg": name, "seed": seed, "A": A, "B": B, "A_after_B": AB, "A_after_B_if_read_ungated": AB_ungated_read}), flush=True)

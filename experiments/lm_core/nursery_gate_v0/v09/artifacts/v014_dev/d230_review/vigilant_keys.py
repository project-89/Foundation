"""VigilantScaffold: do written registers' sensory keys recognize their own cue (key_match >= 0.5)?"""
import sys, os, time
V15 = "/Users/parzival/workspace/foundation-v08/experiments/lm_core/nursery_gate_v0/v15"
sys.path[:0] = [V15, os.path.dirname(V15)]
import numpy as np
from living_scaffold import VigilantScaffold
from minimal_scaffold import W1_BODY, episode
from w1.organism_w1 import Body, Organism
from world1 import make_bandit_world
t0 = time.time()
w = make_bandit_world(101)
org = Organism.grow(Body(**W1_BODY), [101, 101], [101, 202, 0])
sc = VigilantScaffold(organism=org, codes=w.action_codes, hard_gate=False)
C0 = org.C.copy()
rng = np.random.default_rng([101, 7])
cues = w.cues("A")[:3]
order = [c for c in cues for _ in range(6)]; rng.shuffle(order)
for i, c in enumerate(order):
    x, m = w.present(c, rng, 1)
    r0 = sc.resets
    a, r, rep = episode(sc, x[0], m[0], lambda act, t=w.rule[c]: (float(act == t), sc.codes[t]), supersede_budget=2)
    reg = rep["register"]
    km = sc.key_match(x[0], m[0], reg)
    print(f"ep {i:2d} cue {c} reg {reg:2d} r {int(r)} resets+{sc.resets - r0} carved {sorted(sc.carved)} key_match(own reg) {km:.3f} "
          f"|dC[reg,P]|/|C0[reg,P]| {np.linalg.norm(org.C[np.ix_(sc._registers()[reg], range(16))] - C0[np.ix_(sc._registers()[reg], range(16))]) / np.linalg.norm(C0[np.ix_(sc._registers()[reg], range(16))]):.3f}", flush=True)
    if time.time() - t0 > 50: break

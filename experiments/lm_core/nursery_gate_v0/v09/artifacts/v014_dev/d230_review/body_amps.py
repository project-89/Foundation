"""Free-running hidden amplitudes of the d231 bodies (W1 vs 'osc'), and under a clamp."""
import sys, os
V15 = "/Users/parzival/workspace/foundation-v08/experiments/lm_core/nursery_gate_v0/v15"
sys.path[:0] = [V15, os.path.dirname(V15)]
import numpy as np
from living_substrate import LivingSubstrate
from minimal_scaffold import W1_BODY
from w1.organism_w1 import Body, Organism
from world1 import make_bandit_world
BODIES = {"W1": {}, "osc": dict(mu_h=0.5, g_h=-1.0, s6_h=0.0), "mono": dict(g_h=-1.0, s6_h=0.0, init_ph=1.0)}
w = make_bandit_world(101)
for name, kw in BODIES.items():
    org = Organism.grow(Body(**{**W1_BODY, **kw}), [101, 101], [101, 202])
    sub = LivingSubstrate.start(org, 32, rng=np.random.default_rng(1))
    dyn = np.random.default_rng(2)
    rec = sub.run(1500, rng=dyn, record_every=10)[-50:]          # free
    a = np.abs(rec[:, :, 32:]).reshape(50, 32, 16, 2).mean(axis=(0, 3))   # (batch, module)
    x, m = w.present(0, np.random.default_rng(3), 32)
    rec2 = sub.run(200, x, m, rng=dyn, record_every=10)[-10:]   # clamped 200 steps (the probe's input)
    a2 = np.abs(rec2[:, :, 32:]).reshape(10, 32, 16, 2).mean(axis=(0, 3))
    print(f"{name:5s} free: mean |w_H| {a.mean():.3f}, modules >0.4 per trial {np.mean((a>0.4).sum(1)):.2f}, max module {a.max(1).mean():.3f} | "
          f"clamped: mean {a2.mean():.3f}, modules >0.4 {np.mean((a2>0.4).sum(1)):.2f}, max {a2.max(1).mean():.3f}")

"""d319 trace 2 (diagnosis only): the context signal at race time vs at the context write (end of the recall).
Replays the first N pairs of the context world (same draws as context_world.py) and stores, at every target trial, the
bells as the race hears them (before the trial) and, on rewarded trials, as the context write hears them.
usage: python3 trace_timing.py SEED N OUT.npz"""
import sys
import numpy as np
sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402
from lm_core.organism.worlds import make_context_world  # noqa: E402
from trace_cascade import CORE, P, Q, X, Y, PER_COMBO, W, BAR, CONS  # noqa: E402

seed, N, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
world = make_context_world(seed, width=64)
org = gate.make_organism(dict(CORE, context_weight=W, context_split_bar=BAR, context_consistency=CONS), world, seed)
sub = org.substrate
rng = np.random.default_rng([seed, 318])
combos = [(c, t) for c in (P, Q) for t in (X, Y)]
order = [combo for combo in combos for _ in range(PER_COMBO)]
rng.shuffle(order)
race, write, meta = [], [], []
cap = {}
cw = org._context_write
def traced_write(m):
    cap["write"] = (sub.context_read * (sub.bank_state[0] - sub.bank_mean)).copy()
    return cw(m)
org._context_write = traced_write
for i, (c, t) in enumerate(order[:N]):
    noisy, mask = world.present(c, rng, 1)
    org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
    noisy, mask = world.present(t, rng, 1)
    xr = (sub.context_read * (sub.bank_state[0] - sub.bank_mean)).copy()
    cap.pop("write", None)
    _, ok = org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))
    if ok and "write" in cap:
        race.append(xr); write.append(cap["write"]); meta.append((i, c, t, int(org.current_register)))
np.savez(out, race=np.array(race), write=np.array(write), meta=np.array(meta), slot=np.asarray(sub.bank_slot))
print("saved", len(race))

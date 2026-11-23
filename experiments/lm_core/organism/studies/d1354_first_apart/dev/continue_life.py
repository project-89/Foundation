"""development only (DESIGN 11.353, step K0; not an instrument of any test): continue a stored, grown organism's life
for N more sequences of the same world, with options set on the loaded organism, and report what its counters did.
usage (cwd: the patched tree's studies/d388_vocab): continue_life.py PKL SEED K DEPTH N_SEQ OPTIONS_JSON OUT.json
The presentations come from a fresh random stream ([seed, 353]), the same for every arm started from one pickle; the
organism's own streams are the pickle's. The training loop is run_probe.main's, line for line, without checkpoints."""
import json
import os
import pickle
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
S = os.path.join(HERE, "tree", "experiments", "lm_core", "organism", "studies")
sys.path[:0] = [os.path.join(S, "d1213_law")]
import run_probe as rp  # noqa: E402  (its imports install the vocabulary world and put the package on the path)

hw = rp.hw
pkl, seed, K, depth, n_seq = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
options, out_path = json.loads(sys.argv[6]), sys.argv[7]
ALWAYS = os.environ.get("FIRST_ALWAYS") == "1"          # every answer rewarded (the twin's world)
T = 2
t0 = time.time()
world, fillers = hw.make_history_world(seed, K, depth, T, width=64)
with open(pkl, "rb") as f:
    org = pickle.load(f)
for k, v in options.items():
    if not hasattr(type(org), k):
        raise SystemExit(f"the organism's class has no option {k}")
    setattr(org, k, v)
before = dict(org.filing.stats)
in_use_before = int(org.filing.in_use.sum())
contexts, targets = list(range(K)), list(range(K, K + T))
combos = [(c, t) for c in contexts for t in targets]
rng = np.random.default_rng([seed, 353])
order = [combos[i % len(combos)] for i in range(n_seq)]
rng.shuffle(order)
wins = {"context": 0, "target": 0}
filler_wins, curve = 0, []
for i, (c, t) in enumerate(order):
    org.oracle_class = None
    noisy, mask = world.present(c, rng, 1)
    wins["context"] += int(org.learn_from_reward(noisy[0], mask[0], (lambda a: True) if ALWAYS else (lambda a, c=c: world.reward(c, a)))[1])
    for f in fillers:
        noisy, mask = world.present(f, rng, 1)
        filler_wins += int(org.learn_from_reward(noisy[0], mask[0], (lambda a: True) if ALWAYS else (lambda a, f=f: world.reward(f, a)))[1])
    org.oracle_class = c % 4
    noisy, mask = world.present(t, rng, 1)
    ok = int(org.learn_from_reward(noisy[0], mask[0], (lambda a: True) if ALWAYS else (lambda a, c=c, t=t: world.reward_after(c, t, a)))[1])
    wins["target"] += ok
    curve.append(ok)
after = dict(org.filing.stats)
delta = {k: after.get(k, 0) - before.get(k, 0) for k in sorted(set(after) | set(before)) if after.get(k, 0) != before.get(k, 0)}
out = {"pkl": pkl, "options": options, "sequences": n_seq, "items": n_seq * (len(fillers) + 2),
       "right": {"context": wins["context"] / n_seq, "target": wins["target"] / n_seq, "filler": filler_wins / (n_seq * len(fillers))},
       "homes_before": in_use_before, "homes_after": int(org.filing.in_use.sum()), "delta": delta, "curve": curve,
       "seconds": time.time() - t0}
with open(out_path, "w") as f:
    json.dump(out, f)
with open(out_path[:-5] + ".final.pkl", "wb") as f:
    pickle.dump(org, f, protocol=pickle.HIGHEST_PROTOCOL)
print("done", out_path, f"{time.time() - t0:.0f}s", flush=True)

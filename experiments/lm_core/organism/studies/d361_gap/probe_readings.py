"""d361 probe (diagnosis only; DESIGN 11.133): how much class does the reading carry at a new cue's onset?

Runs the many-cues world as sequence_world.main (target 0 first, PER_COMBO pairs per context), then presents target 1
in every context REPS times (each context presented as in the life, a learning presentation, or with learning off
if PROBE_MODE=eval; then the onset read that a target presented next would take; the state restored after each), and
records the reading the rows see at the target's onset (the gain tag: the bank part and, with claim bells, the claim part,
before and after normalization). Reports, over context pairs: the mean cosine of whole readings, of their bank parts
and of their claim parts, for pairs in the same class and in different classes; the claim part's share of the
reading's norm; and r after one delta write of rate ROW_RATE from a zero row (what one reward would give).
usage: python3 probe_readings.py SEED EXTRA_JSON OUT_NPZ [K T PER_COMBO REPS]"""
import json
import pickle
import sys

import numpy as np

HERE = __import__("os").path.abspath(__file__ + "/..")
sys.path[:0] = [__import__("os").path.abspath(HERE + "/../../../..")]
sys.path[:0] = [HERE + "/../d352_sequence", HERE + "/../d326_context_scale"]
from lm_core.organism import gate  # noqa: E402
from context_world_k import CORE  # noqa: E402
from sequence_world import make_sequence_world  # noqa: E402

seed, extra, out = int(sys.argv[1]), json.loads(sys.argv[2]), sys.argv[3]
MODE = __import__("os").environ.get("PROBE_MODE", "learn")     # how the context is presented before the onset read
K, T, per_combo, reps = ((int(x) for x in sys.argv[4:8]) if len(sys.argv) > 7 else (16, 6, 256, 2))
world = make_sequence_world(seed, K, T)
org = gate.make_organism(dict(CORE, **extra), world, seed, 0)
rng = np.random.default_rng([seed, 352])
targets = list(range(K, K + T))


def pair_learn(c, t):
    org.oracle_class = None
    noisy, mask = world.present(c, rng, 1)
    org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
    org.oracle_class = c % 4
    noisy, mask = world.present(t, rng, 1)
    org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))


order = [c for c in range(K) for _ in range(per_combo)]
rng.shuffle(order)
for c in order:
    pair_learn(c, targets[0])
nbank = len(np.asarray(org.substrate.bank_slot))
readings, ctx = [], []
erng = np.random.default_rng([seed, 4361])
for rep in range(reps):
    for c in range(K):
        saved = pickle.dumps(org)
        org.oracle_class = None
        noisy, mask = world.present(c, erng, 1)
        if MODE == "learn":       # a learning presentation, as in the life (its writes are undone by the restore)
            org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
        else:                     # an evaluation presentation (learning off)
            org.respond(noisy[0], mask[0], learn=False, rng=np.random.default_rng([seed, 5361, rep, c, 0]))
        # the target's onset reading: _route calls _gain_onset first, before any step, so reading it here is the same
        org.oracle_class = c % 4
        org._gain_onset(learn=True)
        a = np.array(org._gain_tag)
        readings.append(a)
        ctx.append(c)
        org.__dict__.update(pickle.loads(saved).__dict__)
readings, ctx = np.array(readings), np.array(ctx)
cls = ctx % 4


def cos(x, y):
    nx, ny = np.linalg.norm(x), np.linalg.norm(y)
    return float(x @ y / (nx * ny)) if nx > 0 and ny > 0 else 0.0


rep_tab = {}
for name, sl in (("whole", slice(None)), ("bank", slice(0, nbank)), ("claim", slice(nbank, None))):
    same, diff, selfc = [], [], []
    for i in range(len(ctx)):
        for j in range(i + 1, len(ctx)):
            v = cos(readings[i, sl], readings[j, sl])
            if ctx[i] == ctx[j]:
                selfc.append(v)
            elif cls[i] == cls[j]:
                same.append(v)
            else:
                diff.append(v)
    rep_tab[name] = (np.mean(selfc) if selfc else float("nan"), np.mean(same) if same else float("nan"),
                     np.mean(diff) if diff else float("nan"))
share = np.linalg.norm(readings[:, nbank:], axis=1) / np.maximum(np.linalg.norm(readings, axis=1), 1e-300)
print(f"seed {seed} ({MODE} context presentations): bank coords {nbank}, claim coords {readings.shape[1] - nbank}; claim share of the reading's norm "
      f"{share.mean():.3f} (min {share.min():.3f}, max {share.max():.3f})")
for name, (sc, s, d) in rep_tab.items():
    print(f"  {name:5s} cosine: same context {sc:.3f}, same class {s:.3f}, other class {d:.3f}")
ROW_RATE = org.row_rate
print(f"  one reward from a zero row (rate {ROW_RATE}): r in the same class {ROW_RATE * rep_tab['whole'][1]:.3f}, "
      f"other classes {ROW_RATE * rep_tab['whole'][2]:.3f} (bar {org.gain_bar})")
np.savez(out, readings=readings, ctx=ctx, nbank=nbank)

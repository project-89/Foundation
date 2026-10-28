"""d334 diagnosis (DESIGN 11.113; development): what the target memories look like during the stall. Replays
context_world_k.py's training exactly (same seed, same order) for the first N pairs and, every EVERY target trials, prints
for each memory that won a target in that window: its wins and rewards by context, its answer (the action whose code
its answer couplings point to, with the margin over the next), its row length |W|, its fit W.a and excess in each
context (each context's mean onset read so far), its confidence and surprise; plus the window's gate openings and
splits. Diagnosis only (no claim).
usage: python3 stall_probe.py SEED K PER_COMBO N EVERY EXTRA_JSON"""
import json
import sys
from collections import Counter, defaultdict

import numpy as np

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402
from lm_core.organism.worlds import make_context_world_k  # noqa: E402
sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../d326_context_scale")]
from context_world_k import CORE  # noqa: E402

seed, K, per_combo, N, every = (int(x) for x in sys.argv[1:6])
extra = json.loads(sys.argv[6])
world = make_context_world_k(seed, K, 2, width=64)
org = gate.make_organism(dict(CORE, **extra), world, seed)
body = org.body
rng = np.random.default_rng([seed, 326])
contexts, targets = list(range(K)), [K, K + 1]
combos = [(c, t) for c in contexts for t in targets]
order = [cb for cb in combos for _ in range(per_combo)]
rng.shuffle(order)
codes = np.exp(1j * np.asarray(org.action_codes, dtype=float))
codes = codes / np.linalg.norm(codes, axis=1, keepdims=True)
mouth = org._mouth_units
d0 = getattr(org, "gain_dead", 0.0)


def answer(m):
    A = body.C[np.ix_(mouth, body.register_units(m))]
    s = np.sort(np.abs(codes.conj() @ A).sum(axis=1))[::-1]
    return int(np.argmax(np.abs(codes.conj() @ A).sum(axis=1))), float(s[0] - s[1])


reads = defaultdict(list)
win = defaultdict(lambda: defaultdict(Counter))      # target -> memory -> context -> wins
rew = defaultdict(lambda: defaultdict(Counter))
ev0 = dict(org.filing.stats)
for i, (c, t) in enumerate(order[:N]):
    noisy, mask = world.present(c, rng, 1)
    org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
    noisy, mask = world.present(t, rng, 1)
    _, ok = org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))
    if org._gain_tag is not None:
        reads[c].append(np.asarray(org._gain_tag).copy())
    m = int(org.current_register)
    win[t][m][c] += 1
    rew[t][m][c] += int(ok)
    if (i + 1) % every == 0:
        mean = {k: (lambda v: v / max(np.linalg.norm(v), 1e-12))(np.mean(reads[k], axis=0)) for k in reads}
        ev = {k: org.filing.stats.get(k, 0) - ev0.get(k, 0) for k in ("phys_gate_opened", "context_splits")}
        ev0 = dict(org.filing.stats)
        print(f"\n=== trials {i + 1 - every}-{i}: {ev}")
        for tt in targets:
            rule = [world.context_rule[(k, tt)] for k in contexts]
            print(f" target {tt}: rule by context {rule}")
            for mm, cnt in sorted(win[tt].items(), key=lambda kv: -sum(kv[1].values())):
                W = body.ctx_w[mm]
                nW = float(np.linalg.norm(W))
                fit = [float(W @ mean[k]) if k in mean else 0.0 for k in contexts]
                exc = [max(nW - f - d0, 0.0) / (1.0 - d0) for f in fit]
                a, marg = answer(mm)
                print(f"  mem {mm:2d} wins {sum(cnt.values()):3d} rewarded {sum(rew[tt][mm].values()):3d} | by ctx "
                      + " ".join(f"{k}:{cnt.get(k, 0)}/{rew[tt][mm].get(k, 0)}" for k in contexts)
                      + f" | answer {a} (+{marg:.2f}) |W| {nW:.2f} conf {org.filing.confidence[mm]:.2f} "
                      f"surp {org.filing.surprise[mm]:.2f}")
                print("      fit " + " ".join(f"{f:+.2f}" for f in fit) + "   excess " + " ".join(f"{e:.2f}" for e in exc))
        win.clear()
        rew.clear()

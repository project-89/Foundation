"""Development analysis of trace_rc.py output: how the target siblings learn (11.143's diagnosis).
usage: python3 analyze_tr.py PREFIX"""
import sys
import numpy as np
sys.path[:0] = ["/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/studies/d369_history"]
import history_world as hw  # noqa: E402

z = np.load(sys.argv[1] + ".npz")
seed, depth, pc = int(z["seed"]), int(z["depth"]), int(z["per_combo"])
K, T = 8, 2
world, fillers = hw.make_history_world(seed, K, depth, T, width=64)
combos = [(c, t) for c in range(K) for t in range(K, K + T)]
order = [combo for combo in combos for _ in range(pc)]
np.random.default_rng([seed, 326]).shuffle(order)
learn, reg, act, match, rew = z["learn"], z["reg"], z["act"], z["match"], z["rew"]
G = depth + 1
n = len(order)
idx = np.flatnonzero(learn)[: n * G]
assert len(idx) == n * G, (len(idx), n * G)
ti = idx[np.arange(n) * G + depth]                      # the target presentations in training
treg, tact, tmatch = reg[ti], act[ti], match[ti]
trew = rew[np.arange(n) * G + depth]
right_act = {}
for c, t in combos:
    right_act[(c, t)] = [a for a in range(4) if world.reward_after(c, t, a)][0]
cls = np.array([c % 4 for c, _ in order]); tg = np.array([t for _, t in order])
ra = np.array([right_act[o] for o in order])
print(f"seed {seed} DEPTH {depth}: {n} training trials; target reward rate by eighth:",
      [round(float(trew[i * n // 8:(i + 1) * n // 8].mean()), 2) for i in range(8)])
for t in range(K, K + T):
    sel = tg == t
    regs = sorted(set(treg[sel].tolist()))
    print(f"== target {t}: routed to {len(regs)} registers")
    for m in regs:
        s2 = sel & (treg == m)
        rows = []
        for w in range(4):
            win = np.zeros(n, bool); win[w * n // 4:(w + 1) * n // 4] = True
            q = s2 & win
            if q.sum() == 0:
                rows.append("   -   "); continue
            acts = np.bincount(tact[q], minlength=4)
            rows.append(f"{q.sum():4d} a{acts.argmax()}({acts.max() / q.sum():.2f}) r{trew[q].mean():.2f}")
        # the slot's match at the trials of each class (all target-t trials, the whole training), and by quarter
        msep = [float(np.nanmean(tmatch[sel & (cls == k), m])) for k in range(4)]
        print(f"  reg {m:2d}: wins by quarter [{' | '.join(rows)}]; mean match by class {np.round(msep, 2)}")
# the race: how often the winner had the largest match among the target's registers
for t in range(K, K + T):
    sel = np.flatnonzero(tg == t)
    regs = sorted(set(treg[sel].tolist()))
    best = np.array([regs[int(np.nanargmax(tmatch[i, regs]))] for i in sel])
    agree = best == treg[sel]
    print(f"target {t}: winner = the largest match among its {len(regs)} registers on {agree.mean():.2f} of trials;"
          f" by quarter {[round(float(agree[w * len(sel) // 4:(w + 1) * len(sel) // 4].mean()), 2) for w in range(4)]}")

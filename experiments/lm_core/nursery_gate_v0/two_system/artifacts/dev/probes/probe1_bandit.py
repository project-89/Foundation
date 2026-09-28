"""Dev probe 1 (seed 101): instrument v07-two-system and v07-no-replay on bandit A then B.
Per day: training success, register-search outcomes, archive size, and each sleep's cold-commit verdict."""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
TS = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path[:0] = [TS, os.path.join(os.path.dirname(TS), "w1"), os.path.dirname(TS)]
import gate_2s  # noqa: rebinds the W1 hooks
import gate_w1 as G
from world1 import make_bandit_world
arm = sys.argv[1]; seed = int(sys.argv[2])
world = make_bandit_world(seed)
org, lr = G.build(arm, "native", seed, 0)
rng, rr = np.random.default_rng([seed, 7]), np.random.default_rng([seed, 8])
out = []
for phase in ("A", "B"):
    for day in range(6):
        n0, s0 = len(lr.log), len(lr.sleep_log)
        succ = G.train(lr, org, world, world.cues(phase), 16, rng, rr, False)
        ep = lr.log[n0:]
        acc, per = G.evaluate(lr, org, world, "A", 0)
        accB, _ = G.evaluate(lr, org, world, "B", 1)
        rec = {"phase": phase, "day": day, "train_success": round(succ, 3),
               "blocked_no_register": sum(1 for x in ep if x[3] == -1),
               "resets_mean": round(float(np.mean([x[3] for x in ep if x[3] >= 0] or [0])), 2),
               "committed": int(lr.committed.sum()), "carved": int(lr.carved.sum()),
               "archive": len(lr.archive), "sleeps": [list(map(lambda v: round(v, 3) if isinstance(v, float) else v, s)) for s in lr.sleep_log[s0:]],
               "T_abs": round(float(np.abs(org.T).mean()), 5), "evalA": round(acc, 3), "evalB": round(accB, 3)}
        print(json.dumps(rec), flush=True)

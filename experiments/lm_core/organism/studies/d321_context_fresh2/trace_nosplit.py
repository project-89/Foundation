"""d321 trace (diagnosis only; judged after the verdict, changes nothing): why did a target cue keep ONE memory that never
split? Replays the context world's training on one seed exactly as context_world.py does (the d321 organism; reads
state only) and records every target trial: the context, the target, the winning register and whether the search
accepted it, the action, the reward, the winner's confidence before and after and its surprise after, whether the
trial was a depression, a crossing or a split, and the winner's answer couplings' pull toward each action.
usage: python3 trace_nosplit.py SEED OUT.json
"""
import json
import sys
import time

import numpy as np

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402
from lm_core.organism.worlds import make_context_world  # noqa: E402

CORE = {"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": True,
        "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace",
        "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional",
        "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0,
        "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0,
        "bank": 384, "bank_source": "slots"}
CTX = {"context_weight": 5.0, "context_split_bar": -0.3, "context_consistency": 2.0,
       "context_learning": "eligibility", "context_depression": 0.5}
P, Q, X, Y = 0, 1, 2, 3
PER_COMBO = 192


def main(seed, out_path):
    t0 = time.time()
    world = make_context_world(seed, width=64)
    org = gate.make_organism(dict(CORE, **CTX), world, seed)
    body = org.body
    rng = np.random.default_rng([seed, 318])
    combos = [(c, t) for c in (P, Q) for t in (X, Y)]
    order = [combo for combo in combos for _ in range(PER_COMBO)]
    rng.shuffle(order)
    codes = np.exp(1j * np.asarray(world.action_codes, dtype=float))
    codes = codes / np.linalg.norm(codes, axis=1, keepdims=True)
    rows = []

    def pull(m):
        """How strongly register m's answer couplings point at each action's mouth pattern."""
        units = body.register_units(m)
        A = body.C[np.ix_(org._mouth_units, units)]          # mouth <- register
        return [round(float(np.linalg.norm(c.conj() @ A)), 3) for c in codes]

    for c, t in order:
        noisy, mask = world.present(c, rng, 1)
        org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
        noisy, mask = world.present(t, rng, 1)
        conf = org.filing.confidence
        before = None if conf is None else conf.copy()
        n_dep = org.filing.stats.get("context_depressions", 0)
        n_split = org.filing.stats.get("context_splits", 0)
        n_cross = len(org.crossing_log)
        action, ok = org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))
        conf = org.filing.confidence
        won = int(org.current_register)
        rows.append({"trial": org._trials, "c": c, "t": t, "won": won, "acc": bool(org.last_search_accepted),
                     "action": int(action), "ok": bool(ok),
                     "c_before": None if before is None else round(float(before[won]), 3),
                     "c_after": None if conf is None else round(float(conf[won]), 3),
                     "s_after": None if org.filing.surprise is None else round(float(org.filing.surprise[won]), 3),
                     "dep": org.filing.stats.get("context_depressions", 0) > n_dep,
                     "split": org.filing.stats.get("context_splits", 0) > n_split,
                     "cross": len(org.crossing_log) > n_cross, "pull": pull(won)})
    with open(out_path, "w") as f:
        json.dump({"seed": seed, "rows": rows, "seconds": time.time() - t0}, f)
    print(f"seed {seed}: {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]), sys.argv[2])

"""TASK 2: how fast do the fast-kernel and exact-kernel trajectories separate? Two organisms grown from the same seed, the
same presentations (each with its own copy of the presentation rng), one on kernel "exact", one on "fast". Each run()
call is recorded every step (record_every=1 changes nothing in the dynamics) for the first STEP_CALLS calls; for every
call the end-of-call max |state difference| and max |C difference| are kept, and the windows' outcomes (race winner,
answer, reward) are compared until they first differ.
usage: diverge.py REPO SEED K PER_COMBO EXTRA.json OUT.json"""
import json
import sys

import numpy as np

REPO = sys.argv[1]
sys.path[:0] = [REPO + "/experiments"]
from lm_core.organism import dynamics, gate  # noqa: E402
from lm_core.organism.worlds import make_context_world_k  # noqa: E402

seed, K, per_combo, out_path = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[6]
extra = json.load(open(sys.argv[5]))
CORE = {"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": True,
        "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace",
        "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional",
        "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0,
        "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0,
        "bank": 384, "bank_source": "slots", "context_weight": 5.0, "context_split_bar": -0.3}
STEP_CALLS = 40

world = make_context_world_k(seed, K, 2, width=64)
orgs = {k: gate.make_organism(dict(CORE, **extra), world, seed) for k in ("exact", "fast")}
for k, o in orgs.items():
    o.substrate.kernel = k
assert np.array_equal(orgs["exact"].body.C, orgs["fast"].body.C)

orig_run = dynamics.run
log = {"exact": [], "fast": []}


def wrapped(substrate, steps, cue=None, cue_mask=None, target=None, nudge=0.0, excitability_offset=None, rng=None,
            record_every=0, clamp=None):
    a = (cue, cue_mask, target, nudge, excitability_offset, rng)
    kw = {"clamp": clamp}
    k = substrate.kernel
    i = len(log[k])
    if i < STEP_CALLS:
        full = orig_run(substrate, steps, *a, record_every=1, **kw)
        log[k].append((steps, full[:, 0, :].copy(), substrate.state[0].copy()))
        if record_every:
            return full[record_every - 1::record_every]
        return np.empty((0,) + full.shape[1:], dtype=np.complex128)
    out = orig_run(substrate, steps, *a, record_every=record_every, **kw)
    log[k].append((steps, None, substrate.state[0].copy()))
    return out


dynamics.run = wrapped
rngs = {k: np.random.default_rng([seed, 326]) for k in orgs}
combos = [(c, t) for c in range(K) for t in (K, K + 1)]
order = [combo for combo in combos for _ in range(per_combo)]
rngs["exact"].shuffle(order)
rngs["fast"].shuffle(list(order))          # keep the two rngs in step (same draws)
trials = []
first_outcome_diff = None
for n, (c, t) in enumerate(order):
    rec = {}
    for k, o in orgs.items():
        r = rngs[k]
        noisy, mask = world.present(c, r, 1)
        a1, ok1 = o.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
        noisy, mask = world.present(t, r, 1)
        a2, ok2 = o.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))
        rec[k] = (int(a1), bool(ok1), int(o.current_register), int(a2), bool(ok2))
    same_calls = len(log["exact"]) == len(log["fast"])
    dstate = (float(np.max(np.abs(log["exact"][-1][2] - log["fast"][-1][2]))) if same_calls else float("nan"))
    dC = float(np.max(np.abs(orgs["exact"].body.C - orgs["fast"].body.C)))
    trials.append({"pair": n, "exact": rec["exact"], "fast": rec["fast"], "same_outcomes": rec["exact"] == rec["fast"],
                   "same_number_of_runs": same_calls, "max_dstate_end": dstate, "max_dC": dC,
                   "steps_so_far": int(sum(s for s, _, _ in log["exact"]))})
    if first_outcome_diff is None and rec["exact"] != rec["fast"]:
        first_outcome_diff = n

# per-step divergence over the first STEP_CALLS calls (while both made the same calls)
per_step = []
for (s1, f1, _), (s2, f2, _) in zip(log["exact"][:STEP_CALLS], log["fast"][:STEP_CALLS]):
    if s1 != s2:
        break
    per_step.extend(np.max(np.abs(f1 - f2), axis=1).tolist())
per_step = np.array(per_step)
marks = [1, 10, 100, 300, 600, 1000, 2000, 3000, 5000, 8000, len(per_step)]
print(f"seed {seed}: per-step max|state_exact - state_fast| over the first {len(per_step)} steps:")
for m in marks:
    if m <= len(per_step):
        print(f"   step {m:6d}: {per_step[m - 1]:.2e}   (max so far {per_step[:m].max():.2e})")
print(f"first pair whose outcome (actions, rewards, routed register) differs: {first_outcome_diff}")
for tr in trials[:: max(1, len(trials) // 16)]:
    print(f"   pair {tr['pair']:3d} steps {tr['steps_so_far']:7d} same outcomes {tr['same_outcomes']!s:5s} "
          f"same #runs {tr['same_number_of_runs']!s:5s} max|dstate| {tr['max_dstate_end']:.2e} max|dC| {tr['max_dC']:.2e}")
ex = np.mean([t["exact"][4] for t in trials]); fa = np.mean([t["fast"][4] for t in trials])
print(f"training target reward rate: exact {ex:.3f}  fast {fa:.3f}")
json.dump({"per_step": per_step.tolist(), "trials": trials, "first_outcome_diff": first_outcome_diff},
          open(out_path, "w"))

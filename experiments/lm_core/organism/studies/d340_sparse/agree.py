"""Active-set runs vs the exact path: the context world (F2), training then the three evaluations of context_world_k.py.
usage: agree.py REPO MODE SEED K PER_COMBO EXTRA.json REGISTERS BANK OUT.json [EVAL_PER_COMBO]
MODE: exact | aligned | reduced. In exact mode the MISSED-WINNER PROBE runs too: every run with a cue is recorded every
step (record_every=1 only copies states; the trajectory is unchanged), and at the first multiple of the substrate's
sparse_segment at which some register is lit (or at once, if one is lit at the start) the active set is computed from
that exact state (dynamics._active_set); a miss is a register lit at the end of the call that is not in it."""
import hashlib
import json
import sys
import time

import numpy as np

REPO = sys.argv[1]
sys.path[:0] = [REPO + "/experiments"]
from lm_core.organism import dynamics as D  # noqa: E402
from lm_core.organism import gate  # noqa: E402
from lm_core.organism.worlds import make_context_world_k  # noqa: E402

mode, seed, K, per_combo = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
extra = json.load(open(sys.argv[6]))
R, BANK, out_path = int(sys.argv[7]), int(sys.argv[8]), sys.argv[9]
EVAL_PER_COMBO = int(sys.argv[10]) if len(sys.argv) > 10 else 24
CORE = {"selection": "physical", "registers": R, "width": 64, "gap": "decoupled", "gap_every_competition": True,
        "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace",
        "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional",
        "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0,
        "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0,
        "bank": BANK, "bank_bells": BANK // R, "bank_source": "slots", "context_weight": 5.0,
        "context_split_bar": -0.3}
t0 = time.time()
world = make_context_world_k(seed, K, 2, width=64)
import os
TAG = int(os.environ.get("AGREE_TAG", "0"))           # the organism's noise stream (gate.make_organism tag)
org = gate.make_organism(dict(CORE, **extra), world, seed, tag=TAG)
sub, body = org.substrate, org.body
if mode != "exact":
    sub.sparse, sub.sparse_noise = True, mode
fh = body.first_hidden
per = (body.n_units - fh) // R

probe = {"calls": 0, "missed_calls": 0, "races": 0, "missed_races": 0, "set_sizes": [], "misses": []}
if mode == "exact":
    orig = D.run

    def caller():
        f = sys._getframe(2)
        while f is not None and f.f_code.co_name in ("run", "probed"):
            f = f.f_back
        return f.f_code.co_name if f is not None else "?"

    def probed(substrate, steps, cue=None, cue_mask=None, target=None, nudge=0.0, excitability_offset=None, rng=None,
               record_every=0, clamp=None):
        if cue is None or substrate.sensory_hidden_scale == 0.0:
            return orig(substrate, steps, cue, cue_mask, target, nudge, excitability_offset, rng, record_every, clamp)
        name = caller()
        start = substrate.state.copy()
        full = orig(substrate, steps, cue, cue_mask, target, nudge, excitability_offset, rng, 1, clamp)
        end = substrate.state
        seg = int(getattr(substrate, "sparse_segment", 16))
        thr = substrate.lit_threshold
        power_of = lambda st: (np.abs(st[0, fh:]) ** 2).reshape(R, per).sum(axis=1)
        at = None
        if np.any(power_of(start) > thr):
            at = start
        else:
            for t in range(seg, steps, seg):                 # the state after t steps: full[t - 1]
                if np.any(power_of(full[t - 1]) > thr):
                    at = full[t - 1]
                    break
        if at is not None:
            keep = substrate.state
            substrate.state = at.copy()
            active = set(D._active_set(substrate, excitability_offset).tolist())
            substrate.state = keep
            end_lit = set(np.flatnonzero(power_of(end) > thr).tolist())
            missed = sorted(end_lit - active)
            probe["calls"] += 1
            probe["set_sizes"].append(len(active))
            race = name == "_compete" and record_every == 0
            probe["races"] += int(race)
            if missed:
                probe["missed_calls"] += 1
                probe["missed_races"] += int(race)
                probe["misses"].append({"caller": name, "steps": steps, "missed": missed, "in_use":
                                        [bool(org.filing.in_use[m]) for m in missed]})
        if record_every:
            return full[record_every - 1::record_every]
        return np.empty((0,) + full.shape[1:], dtype=np.complex128)

    D.run = probed

rng = np.random.default_rng([seed, 326])
contexts, targets = list(range(K)), list(range(K, K + 2))
combos = [(c, t) for c in contexts for t in targets]
order = [combo for combo in combos for _ in range(per_combo)]
rng.shuffle(order)
trials = []
for c, t in order:
    noisy, mask = world.present(c, rng, 1)
    a1, ok1 = org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
    r1 = int(org.current_register)
    noisy, mask = world.present(t, rng, 1)
    a2, ok2 = org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))
    trials.append([int(a1), int(ok1), r1, int(a2), int(ok2), int(org.current_register)])
train_seconds = time.time() - t0
training = {"context": float(np.mean([x[1] for x in trials])), "target": float(np.mean([x[4] for x in trials]))}
D.run = D.run if mode != "exact" else orig          # evaluations without the probe

erng = np.random.default_rng([seed, 1326])
pairs = [combo for combo in combos for _ in range(EVAL_PER_COMBO)]
erng.shuffle(pairs)
presentations = [(world.present(c, erng, 1), world.present(t, erng, 1)) for c, t in pairs]


def evaluate(replace_bank=None):
    right = {"context": [], "target": []}
    before = []
    for i, ((c, t), ((cn, cm), (tn, tm))) in enumerate(zip(pairs, presentations)):
        r = org.respond(cn[0], cm[0], learn=False, rng=np.random.default_rng([seed, 2326, i, 0]))
        right["context"].append(world.reward(c, r.action))
        before.append(org.substrate.bank_state.copy())
        if replace_bank is not None:
            org.substrate.bank_state = replace_bank(i)
        r = org.respond(tn[0], tm[0], learn=False, rng=np.random.default_rng([seed, 2326, i, 1]))
        right["target"].append(world.reward_after(c, t, r.action))
    return {k: float(np.mean(v)) for k, v in right.items()}, before


normal, before = evaluate()
srng = np.random.default_rng([seed, 3326])
idx = srng.permutation(len(before))
shuffled, _ = evaluate(lambda i: before[idx[i]].copy())
mean_state = np.mean(np.array(before), axis=0)
frozen, _ = evaluate(lambda i: mean_state.copy())
out = {"tag": TAG, "mode": mode if TAG == 0 else f"{mode}-tag{TAG}", "seed": seed, "K": K, "R": R, "bank": BANK, "per_combo": per_combo, "trials": trials,
       "training": training, "eval": normal, "shuffled": shuffled, "frozen": frozen,
       "in_use": int(org.filing.in_use.sum()), "train_seconds": train_seconds, "seconds": time.time() - t0,
       "train_s_per_pair": train_seconds / len(order),
       "hash": hashlib.sha1(org.body.C.tobytes()).hexdigest()[:12]}
if mode == "exact":
    out["probe"] = {k: v for k, v in probe.items() if k != "set_sizes"}
    out["probe"]["mean_set"] = float(np.mean(probe["set_sizes"])) if probe["set_sizes"] else 0.0
json.dump(out, open(out_path, "w"))
print(f"{mode:8s} seed {seed} K={K} R={R}: train {training} eval {normal} shuffled {shuffled['target']:.3f} "
      f"frozen {frozen['target']:.3f} | {train_seconds / len(order):.3f} s/pair train, {out['seconds']:.0f} s total, "
      f"in use {out['in_use']}" + (f" | probe: missed {probe['missed_races']}/{probe['races']} races, "
                                   f"{probe['missed_calls']}/{probe['calls']} calls" if mode == "exact" else ""),
      flush=True)

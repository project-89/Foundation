"""d358 trace (diagnosis only): why does FS4R leave one B class "dead" in the transfer world (d357)?

Replays transfer_world.main's training exactly (same world, organism, rng and order) and records every target trial:
the context and its class, the register that answered (before the evidence gate) and the one the trial's learning
acted on, the reward, and for the answering register its confidence before the trial, onset match r, held gain, the
three sibling-search conditions (sure: confidence >= sure_line; unproven: r < gain_bar; recent: reward trace above
e^-1) and its reward-trace age in presentations, plus the counters the trial moved (sibling failures, newborn or
existing sibling, none, splits, row depressions, recruits, gate openings). Then the normal evaluation (learning off),
which must reproduce the stored result (bit-identity check), with the register that answers each combination.
usage: python3 trace_dead.py SEED PARTITION EXTRA_JSON OUT_JSON [PER_COMBO]"""
import json
import math
import sys

import numpy as np

HERE = __import__("os").path.abspath(__file__ + "/..")
sys.path[:0] = [__import__("os").path.abspath(HERE + "/../../../..")]
sys.path[:0] = [HERE + "/../d348_transfer", HERE + "/../d326_context_scale"]
from lm_core.organism import gate  # noqa: E402
from lm_core.organism import organism as O  # noqa: E402
from context_world_k import CORE, EVAL_PER_COMBO  # noqa: E402
from transfer_world import make_transfer_world  # noqa: E402

seed, partition, extra, out_path = int(sys.argv[1]), sys.argv[2], json.loads(sys.argv[3]), sys.argv[4]
per_combo = int(sys.argv[5]) if len(sys.argv) > 5 else 384
K = 8
COUNTERS = ("sibling_failures", "sibling_new", "sibling_existing", "sibling_none", "context_splits",
            "context_depressions", "recruits_new", "recruits_existing", "recruit_none", "phys_gate_opened")

world, trained_b, held_b = make_transfer_world(seed, K, partition)
org = gate.make_organism(dict(CORE, **extra), world, seed, 0)
A, B = K, K + 1
cls_b = (lambda k: k % 4) if partition == "same" else (lambda k: (k % 4 + k // 4) % 4)

probe = {}
_respond = O.Organism.respond


def respond(self, cue, mask, learn=True, rng=None):
    out = _respond(self, cue, mask, learn=learn, rng=rng)
    if learn and probe.get("armed"):
        m = int(out.register)
        conf = self.filing.confidence
        c = float(conf[m]) if conf is not None else 0.0
        r = float(self._gain_match[m]) if self._gain_match is not None else None
        per = len(self.body.register_units(0))
        age = (self.substrate.elapsed - float(self.body.reward_trace_t[m])) / O.PRESENTATION_TU
        trace = float(self.body.reward_trace[m]) * math.exp(-age / O.SPLIT_RECENT)
        probe.update(m=m, conf=c, r=r, gain=float(self.substrate.input_gain[self.body.first_hidden + m * per]),
                     sure=c >= self.sure_line, unproven=(r is not None and r < self.gain_bar),
                     recent=trace > O.RECENCY_BAR, age=age, lit=int(np.sum(self.filing.in_use)))
    return out


O.Organism.respond = respond

rng = np.random.default_rng([seed, 348])
train_combos = [(c, A) for c in range(K)] + [(c, B) for c in trained_b]
order = [combo for combo in train_combos for _ in range(per_combo)]
rng.shuffle(order)
rows = []
for i, (c, t) in enumerate(order):
    org.oracle_class = None
    noisy, mask = world.present(c, rng, 1)
    org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
    org.oracle_class = c % 4
    noisy, mask = world.present(t, rng, 1)
    stats0 = dict(org.filing.stats)
    probe.clear()
    probe["armed"] = True
    action, ok = org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))
    probe["armed"] = False
    ev = {k: org.filing.stats.get(k, 0) - stats0.get(k, 0) for k in COUNTERS}
    rows.append({"i": i, "c": c, "t": "A" if t == A else "B", "cls": (c % 4) if t == A else cls_b(c),
                 "m": probe.get("m"), "learned_on": int(org.current_register), "ok": int(ok), "action": int(action),
                 "conf": probe.get("conf"), "r": probe.get("r"), "gain": probe.get("gain"), "sure": probe.get("sure"),
                 "unproven": probe.get("unproven"), "recent": probe.get("recent"), "age": probe.get("age"),
                 "lit": probe.get("lit"), "ev": {k: v for k, v in ev.items() if v}})

# the normal evaluation, as transfer_world.main (learning off)
combos = [(c, t) for c in range(K) for t in (A, B)]
erng = np.random.default_rng([seed, 1348])
pairs = [combo for combo in combos for _ in range(EVAL_PER_COMBO)]
erng.shuffle(pairs)
presentations = [(world.present(c, erng, 1), world.present(t, erng, 1)) for c, t in pairs]
by, who = {f"{c}_{t}": [] for c, t in combos}, {f"{c}_{t}": [] for c, t in combos}
for i, ((c, t), ((cn, cm), (tn, tm))) in enumerate(zip(pairs, presentations)):
    org.oracle_class = None
    org.respond(cn[0], cm[0], learn=False, rng=np.random.default_rng([seed, 2348, i, 0]))
    if getattr(org, "claim_bells", 0.0) > 0.0:
        org._claim_decay()
    org.oracle_class = c % 4
    r = org.respond(tn[0], tm[0], learn=False, rng=np.random.default_rng([seed, 2348, i, 1]))
    by[f"{c}_{t}"].append(world.reward_after(c, t, r.action))
    who[f"{c}_{t}"].append(int(r.register))
mean = lambda keys: float(np.mean([x for k in keys for x in by[k]]))
ev = {"A": mean([f"{c}_{A}" for c in range(K)]), "B_trained": mean([f"{c}_{B}" for c in trained_b]),
      "B_held": mean([f"{c}_{B}" for c in held_b]), "by_combo": {k: float(np.mean(v)) for k, v in by.items()},
      "who": {k: sorted(set(v)) for k, v in who.items()}}
print(f"seed {seed} {partition}: A {ev['A']:.3f} B trained {ev['B_trained']:.3f} B held {ev['B_held']:.3f}; "
      f"trained_b {trained_b}", flush=True)
for c in range(K):
    print(f"  context {c} (A class {c % 4}, B class {cls_b(c)}{', B trained' if c in trained_b else ''}): "
          f"A {ev['by_combo'][f'{c}_{A}']:.2f} by {ev['who'][f'{c}_{A}']}; B {ev['by_combo'][f'{c}_{B}']:.2f} by "
          f"{ev['who'][f'{c}_{B}']}")
json.dump({"seed": seed, "partition": partition, "extra": extra, "trained_b": trained_b, "held_b": held_b,
           "eval": ev, "rows": rows}, open(out_path, "w"))

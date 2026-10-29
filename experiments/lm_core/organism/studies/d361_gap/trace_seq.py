"""d361 trace (diagnosis only; DESIGN 11.133): where do a new cue's errors go in the many-cues world (d352)?

Replays sequence_world.main exactly (same world, organism, rng, order and evaluations) and records:
- every learning trial of a NEW target (and, flagged "old", the interleaved trials of earlier targets): the block, the
  context and its class, the register that answered (before the evidence gate) and the one the trial's learning acted
  on, the action and the right action, the reward, and for the answering register its confidence before the trial,
  onset match r, held gain, the three sibling-search conditions (sure, unproven, recent) and the reward-trace age,
  plus the counters the trial moved (sibling search, splits, recruits, gate openings, avoidance);
- every block's evaluation (learning off, the state restored as the harness does): per context, the registers that
  answered and the actions given.
The run's own outputs (curves, blocks to 0.9, errors, final) are recomputed exactly as sequence_world.py, so a trace of a
stored arm must reproduce its stored result.
usage: python3 trace_seq.py SEED EXTRA_JSON OUT_JSON [K T PER_COMBO MAX_BLOCKS]"""
import json
import math
import pickle
import sys
import time

import numpy as np

HERE = __import__("os").path.abspath(__file__ + "/..")
sys.path[:0] = [__import__("os").path.abspath(HERE + "/../../../..")]
sys.path[:0] = [HERE + "/../d352_sequence", HERE + "/../d326_context_scale"]
from lm_core.organism import gate  # noqa: E402
from lm_core.organism import organism as O  # noqa: E402
from context_world_k import CORE  # noqa: E402
from sequence_world import EVAL_REPS, make_sequence_world  # noqa: E402

seed, extra, out_path = int(sys.argv[1]), json.loads(sys.argv[2]), sys.argv[3]
K, T, per_combo, max_blocks = ((int(x) for x in sys.argv[4:8]) if len(sys.argv) > 7 else (16, 6, 256, 12))
COUNTERS = ("sibling_failures", "sibling_new", "sibling_existing", "sibling_none", "context_splits",
            "context_depressions", "recruits_new", "recruits_existing", "recruit_none", "phys_gate_opened",
            "avoid_writes", "avoiding_recalls", "boosted_writes")

probe = {}
_respond = O.Organism.respond


def respond(self, cue, mask, learn=True, rng=None):
    out = _respond(self, cue, mask, learn=learn, rng=rng)
    if learn and probe.get("armed"):
        m = int(out.register)
        conf = self.filing.confidence
        c = float(conf[m]) if conf is not None else 0.0
        gm = getattr(self, "_gain_match", None)
        r = float(gm[m]) if gm is not None else None
        per = len(self.body.register_units(0))
        age = (self.substrate.elapsed - float(self.body.reward_trace_t[m])) / O.PRESENTATION_TU
        trace = float(self.body.reward_trace[m]) * math.exp(-age / O.SPLIT_RECENT)
        probe.update(m=m, accepted=bool(self.last_search_accepted), conf=c, r=r,
                     gain=float(self.substrate.input_gain[self.body.first_hidden + m * per]),
                     sure=c >= self.sure_line, unproven=(r is not None and r < self.gain_bar),
                     recent=trace > O.RECENCY_BAR, age=age, lit=int(np.sum(self.filing.in_use)))
    return out


O.Organism.respond = respond

t0 = time.time()
world = make_sequence_world(seed, K, T)
org = gate.make_organism(dict(CORE, **extra), world, seed, 0)
rng = np.random.default_rng([seed, 352])
targets = list(range(K, K + T))
answer = {(c, t): int(world.context_rule[(c, t)]) for c in range(K) for t in targets}
rows, evals = [], []


def pair(c, t, learn=True, erng=None, i=0, record=None):
    org.oracle_class = None
    noisy, mask = world.present(c, erng if erng is not None else rng, 1)
    if learn:
        org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
    else:
        org.respond(noisy[0], mask[0], learn=False, rng=np.random.default_rng([seed, 2352, i, 0]))
    org.oracle_class = c % 4
    noisy, mask = world.present(t, erng if erng is not None else rng, 1)
    if learn:
        stats0 = dict(org.filing.stats) if record is not None else None
        probe.clear()
        probe["armed"] = record is not None
        action, ok = org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))
        probe["armed"] = False
        if record is not None:
            ev = {k: org.filing.stats.get(k, 0) - stats0.get(k, 0) for k in COUNTERS}
            record.update(c=c, cls=c % 4, m=probe.get("m"), learned_on=int(org.current_register), ok=int(ok),
                          action=int(action), right=answer[(c, t)], accepted=probe.get("accepted"),
                          conf=probe.get("conf"), r=probe.get("r"), gain=probe.get("gain"), sure=probe.get("sure"),
                          unproven=probe.get("unproven"), recent=probe.get("recent"), age=probe.get("age"),
                          lit=probe.get("lit"), ev={k: v for k, v in ev.items() if v})
            rows.append(record)
        return int(ok)
    r = org.respond(noisy[0], mask[0], learn=False, rng=np.random.default_rng([seed, 2352, i, 1]))
    ok = int(world.reward_after(c, t, r.action))
    if record is not None:
        record.setdefault("who", []).append((c, int(r.register), int(r.action), ok))
    return ok


def evaluate(ts, tag, note=None):
    saved = pickle.dumps(org)
    erng = np.random.default_rng([seed, 1352, tag])
    acc, i = {}, 0
    rec = {"tag": tag, **(note or {})}
    for t in ts:
        v = []
        for c in range(K):
            for _ in range(EVAL_REPS):
                v.append(pair(c, t, learn=False, erng=erng, i=i, record=rec if note is not None else None))
                i += 1
        acc[t - K] = float(np.mean(v))
    org.__dict__.update(pickle.loads(saved).__dict__)
    if note is not None:
        rec["acc"] = acc
        evals.append(rec)
    return acc


order = [c for c in range(K) for _ in range(per_combo)]
rng.shuffle(order)
first = [pair(c, targets[0]) for c in order]
out = {"seed": seed, "K": K, "T": T, "per_combo": per_combo, "extra": extra,
       "target0_last_quarter": float(np.mean(first[3 * len(first) // 4:])), "targets": [],
       "answers": {str(t - K): [answer[(k, t)] for k in range(4)] for t in targets}}
print(f"target 0 last quarter {out['target0_last_quarter']:.3f}; in use {int(org.filing.in_use.sum())}", flush=True)
tag = 0
for j in range(1, T):
    t = targets[j]
    curve, blocks_to = [], None
    tag += 1
    curve.append(evaluate([t], tag, {"target": j, "block": 0})[j])
    errors = 0
    for b in range(1, max_blocks + 1):
        block = [(c, t) for c in range(K)] + [(c, targets[(b + c) % j]) for c in range(K)]
        rng.shuffle(block)
        for c, tt in block:
            ok = pair(c, tt, record={"target": tt - K, "new": tt == t, "learning": j, "block": b})
            if tt == t:
                errors += 1 - ok
        tag += 1
        curve.append(evaluate([t], tag, {"target": j, "block": b})[j])
        if blocks_to is None and curve[-1] >= 0.9:
            blocks_to = b
            break
    out["targets"].append({"target": j, "curve": curve, "blocks_to_0.9": blocks_to, "errors": errors})
    print(f"target {j}: blocks to 0.9 {blocks_to}, errors {errors}, curve " + " ".join(f"{x:.2f}" for x in curve),
          flush=True)
tag += 1
out["final"] = evaluate(targets, tag)
out["in_use"] = int(org.filing.in_use.sum())
out["seconds"] = time.time() - t0
out["rows"], out["evals"] = rows, evals
out["stats"] = {k: v for k, v in org.filing.stats.items() if isinstance(v, (int, float))}
print("final " + " ".join(f"{k}:{v:.2f}" for k, v in out["final"].items()) + f" ({out['seconds']:.0f}s)", flush=True)
with open(out_path, "w") as f:
    json.dump(out, f)

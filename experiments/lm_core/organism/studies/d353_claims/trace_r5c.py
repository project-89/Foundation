"""d353 trace (diagnosis only; DESIGN 11.125): why do claim bells break the Gate's revision rung (R5)?

Runs gate.part_life for one arm and seed (d353's Gate config) and records, at every learning trial of the revision
(the 10 trials of R5 and the 20/40 practice copies), the register that answered (routed), whether it was rewarded, its
onset match r and held input gain, the match and gain of the register that answered the revised cue just BEFORE the
revision (the old memory), and the sibling-search counters. Prints a per-trial table for the 10 trials of R5.
usage: python3 trace_r5c.py CONFIG_JSON ARM SEED OUT_JSON"""
import json
import sys

import numpy as np

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402
from lm_core.organism import organism as O  # noqa: E402

cfg = json.load(open(sys.argv[1]))[sys.argv[2]]
seed = int(sys.argv[3])
state = {"trains": 0, "phase": "A", "old": None, "c_star": None}
rows = []
_train = gate.train


def train(org, *a, **k):
    state["phase"] = "A" if state["trains"] == 0 else "B"
    state["trains"] += 1
    out = _train(org, *a, **k)
    state["phase"] = "after_" + state["phase"]
    return out


gate.train = train
_draw = gate._revision_draw


def draw(world, s):
    c_star, new_action = _draw(world, s)
    state["c_star"] = c_star
    return c_star, new_action


gate._revision_draw = draw
_lfr = O.Organism.learn_from_reward


def lfr(self, cue, mask, is_rewarded):
    if state["phase"] != "after_B":
        return _lfr(self, cue, mask, is_rewarded)
    stats0 = dict(self.filing.stats)
    action, rewarded = _lfr(self, cue, mask, is_rewarded)
    m = int(self.current_register)
    per = len(self.body.register_units(0))
    g = np.asarray(self.substrate.input_gain, float)
    gain_of = lambda r: float(g[self.body.first_hidden + r * per]) if r is not None else None
    match = np.asarray(self._gain_match, float) if self._gain_match is not None else None
    old = state["old"]
    rows.append({"routed": m, "rewarded": int(rewarded), "action": int(action),
                 "r": float(match[m]) if match is not None else None, "gain": gain_of(m),
                 "old": old, "old_r": float(match[old]) if (match is not None and old is not None) else None,
                 "old_gain": gain_of(old),
                 "conf_old": float(self.filing.confidence[old]) if (old is not None and self.filing.confidence is not None) else None,
                 "claim_old": float(self._claim[old]) if (old is not None and hasattr(self, "_claim")) else None,
                 "sib": {k: self.filing.stats.get(k, 0) - stats0.get(k, 0) for k in
                         ("sibling_failures", "sibling_new", "sibling_existing", "recruits_new", "context_splits")}})
    return action, rewarded


O.Organism.learn_from_reward = lfr
# hook the first revision trial to fix the old memory before any revision write
_lfr2 = O.Organism.learn_from_reward


def lfr2(self, cue, mask, is_rewarded):
    if state["phase"] == "after_B" and state["old"] is None and state["c_star"] is not None:
        import pickle
        side = pickle.loads(pickle.dumps(self))
        r = side.respond(cue, mask, learn=False, rng=np.random.default_rng([seed, 998]))
        state["old"] = int(r.register)
    return lfr(self, cue, mask, is_rewarded)


O.Organism.learn_from_reward = lfr2
rec = gate.part_life(seed, cfg)
v = rec["revision"]
print(f"{sys.argv[2]} seed {seed}: revision new {v['new_rule']:.2f}, curve {v['curve']}, after restart new "
      f"{v['new_rule_after_restart']:.2f} old {v['old_rule_after_restart']:.2f}; old memory {state['old']}")
print("trial | routed | rewarded | r | gain | old r | old gain | old conf | old claim | sibling counters")
for i, r in enumerate(rows[:10]):
    f = lambda x: "-" if x is None else f"{x:+.2f}"
    print(f"{i:5d} | {r['routed']:6d} | {r['rewarded']:8d} | {f(r['r'])} | {f(r['gain'])} | {f(r['old_r'])} | "
          f"{f(r['old_gain'])} | {f(r['conf_old'])} | {f(r['claim_old'])} | {r['sib']}")
json.dump({"rows": rows, "revision": v, "old": state["old"]}, open(sys.argv[4], "w"), indent=1)

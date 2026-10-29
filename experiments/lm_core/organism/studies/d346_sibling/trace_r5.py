"""d346 trace (diagnosis only; the verdict stands): why the sibling search loses the Gate's R5.
Runs gate.part_life for one arm and seed (the d346 config) and logs every sibling failure with the phase it fell in
(A learning, B learning, the revision), the slot's confidence, onset match r, and whether its reward trace is still
recent (the split's recency guard, 11.103, which the sibling search does not consult).
usage: python3 trace_r5.py CONFIG_JSON ARM SEED OUT_JSON"""
import json
import math
import os
import sys

sys.path[:0] = [os.path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402
from lm_core.organism import organism as O  # noqa: E402

cfg = json.load(open(sys.argv[1]))[sys.argv[2]]
seed = int(sys.argv[3])
state = {"phase": "A", "trains": 0}
log = []
_train = gate.train


def train(org, *a, **k):
    state["phase"] = "A" if state["trains"] == 0 else "B"
    state["trains"] += 1
    out = _train(org, *a, **k)
    state["phase"] = "after_" + state["phase"]
    return out


gate.train = train
_sib = O.Organism._sibling_failure


def sib(self, m):
    hit = _sib(self, m)
    if hit:
        age = self.substrate.elapsed - float(self.body.reward_trace_t[m])
        trace = float(self.body.reward_trace[m]) * math.exp(-age / self._recency_tau)
        log.append({"phase": state["phase"], "m": int(m), "conf": float(self.filing.confidence[m]),
                    "r": float(self._gain_match[m]), "trace": trace, "recent": trace > O.RECENCY_BAR})
    return hit


O.Organism._sibling_failure = sib
rec = gate.part_life(seed, cfg)
v = rec["revision"]
print("revision new %.2f restart new %.2f old %.2f" % (v["new_rule"], v["new_rule_after_restart"], v["old_rule_after_restart"]))
for ph in sorted({e["phase"] for e in log}):
    es = [e for e in log if e["phase"] == ph]
    print(f"{ph}: sibling failures {len(es)}, recent {sum(e['recent'] for e in es)}, "
          f"r median {sorted(e['r'] for e in es)[len(es) // 2]:+.2f}, conf median {sorted(e['conf'] for e in es)[len(es) // 2]:.2f}")
json.dump({"log": log, "revision": v}, open(sys.argv[4], "w"), indent=1)

"""R5 FRAGILITY (development; DESIGN 11.150): the Gate's life on one seed with the native organism's noise stream
moved (make_organism's tag 0 -> TAG; the world, the schedule and the evaluation streams unchanged), for one arm's
config; writes the life record and prints the revision. Question: does X1's seed-106 revision (d376: new rule 1.00)
survive other noise streams, and does X2's (d379: 0.50) fail on them? If X1 also loses it under a gate-free change,
X2's failure is this seed's fragility, not the gate.
usage (from studies/d379_write_gate): python3 probes/r5_fragility.py SEED TAG OUT.json CONFIG_JSON"""
import json
import os
import sys

sys.path[:0] = [os.path.abspath(__file__ + "/../../../../../..")]
from lm_core.organism import gate  # noqa: E402

seed, tag, out, cfg = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], json.loads(sys.argv[4])
_make = gate.make_organism


def make(config, world, s, t=0):
    return _make(config, world, s, t + tag if t == 0 else t)


gate.make_organism = make
r = gate.part_life(seed, cfg)
json.dump(r, open(out, "w"))
v = r["revision"]
print(json.dumps({"seed": seed, "tag": tag, "new_rule": v["new_rule"], "after_restart_new": v["new_rule_after_restart"],
                  "after_restart_old": v["old_rule_after_restart"], "more_practice": v["new_rule_after_more_practice"],
                  "curve": "".join(map(str, v["curve"])), "phys_gate_opened": r["routing"]["address"].get("phys_gate_opened", 0),
                  "recruit_none": r["routing"]["address"].get("recruit_none", 0), "A_after_B": r["A_after_B"]}))

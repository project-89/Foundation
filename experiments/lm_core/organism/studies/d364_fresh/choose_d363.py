"""d363's decision (DESIGN 11.135), applied once to d363's results; writes decision_d363.json here.
FS4RXO QUALIFIES if 11.118's E1-E8 hold (judge_d346.py's chosen.json lists the qualifiers). If it qualifies and Part C's
judge prints ALL CLAIMS HOLD (C_FS4RXO/C.log), d364 runs Parts S, C and G; if it qualifies without C1-C6, Parts S and G;
if it does not qualify, d364 does not run.
usage: python3 choose_d363.py D363_DIR"""
import json
import os
import sys

d = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
E = json.load(open(os.path.join(d, "results_E", "chosen.json")))
arms = {line.split("|", 1)[0]: line.split("|", 1)[1].strip() for line in open(os.path.join(d, "arms_E.txt")) if line.strip()}
qualifies = "FS4RXO" in E.get("qualifiers", [])
log = "".join(open(p).read() for p in (os.path.join(d, "C_FS4RXO", n) for n in ("C.log", "judge.out"))
              if os.path.exists(p))
shared = qualifies and "ALL CLAIMS HOLD" in log and "DO NOT ALL HOLD" not in log
out = {"arm": "FS4RXO", "qualifies": qualifies, "shared": shared, "extra": json.loads("{" + arms["FS4RXO"] + "}")}
print(f"FS4RXO: E1-E8 {'hold' if qualifies else 'do not all hold'}; C1-C6 {'hold' if shared else 'do not all hold'} -> "
      + ("d364 Parts S, C and G" if shared else "d364 Parts S and G" if qualifies else "d364 does not run"))
json.dump(out, open(os.path.join(here, "decision_d363.json"), "w"), indent=1)

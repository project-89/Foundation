"""d367's choice (DESIGN 11.138), applied once to d367's results; writes decision_d367.json here.
An arm QUALIFIES if 11.118's E1-E8 hold (judge_d346.py's chosen.json lists the qualifiers). The CHOSEN arm: among the
qualifiers that also meet d353's C1-C6 (C_<arm>'s judge prints ALL CLAIMS HOLD), the one with the lower d366 errors
ratio (FS4RXOST before FS4RXOT); if no qualifier meets C1-C6, the lower-ratio qualifier, for Parts S and G only
("shared": false); if none qualifies, d368 does not run.
usage: python3 choose_d367.py D367_DIR"""
import json
import os
import sys

d = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
ORDER = ("FS4RXOST", "FS4RXOT")          # d366 errors ratio 0.56, 0.69
E = json.load(open(os.path.join(d, "results_E", "chosen.json")))
arms = {line.split("|", 1)[0]: line.split("|", 1)[1].strip() for line in open(os.path.join(d, "arms_E.txt")) if line.strip()}
qual = [a for a in ORDER if a in E.get("qualifiers", [])]


def shared(a):
    log = "".join(open(p).read() for p in (os.path.join(d, f"C_{a}", n) for n in ("C.log", "judge.out")) if os.path.exists(p))
    return "ALL CLAIMS HOLD" in log and "DO NOT ALL HOLD" not in log


for a in ORDER:
    print(f"{a}: E1-E8 {'hold' if a in qual else 'do not all hold'}; C1-C6 {'hold' if shared(a) else 'do not all hold'}")
pool = [a for a in qual if shared(a)]
out = {"arm": None, "qualifies": bool(qual), "shared": False, "qualifiers": qual}
if pool:
    out.update(arm=pool[0], shared=True)
elif qual:
    out.update(arm=qual[0])
if out["arm"]:
    out["extra"] = json.loads("{" + arms[out["arm"]] + "}")
print(f"chosen: {out['arm']} (Parts S and G{', and C' if out['shared'] else ''})" if out["arm"] else "none qualifies: d368 does not run")
json.dump(out, open(os.path.join(here, "decision_d367.json"), "w"), indent=1)

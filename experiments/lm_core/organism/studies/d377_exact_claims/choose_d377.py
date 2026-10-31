"""d377's arm (DESIGN 11.148): the rules of 11.146 and 11.147 applied once. X1 = FS4RXOSTP (d367's FS4RXOST +
recency_period 6) if judge_d376.py sent it to fresh seeds, else FS4RXOST as built; X2 = FS4RXOSTPW (X1 + write_gate
"successor", SCAFFOLD) if judge_d379.py's verdict says X2 goes on, with DEPTH 8 claimed only if its P+ held. Writes
decision_d377.json for run_d377.sh and the judges.
usage: python3 choose_d377.py D376_JUDGE_OUT VERDICT_D379_JSON OUT_JSON"""
import json
import os
import sys

judge, verdict_path, out = sys.argv[1], sys.argv[2], sys.argv[3]
x1 = "X1 GOES TO FRESH SEEDS" in open(judge).read()
verdict = json.load(open(verdict_path)) if os.path.exists(verdict_path) else {}
x2 = bool(x1 and verdict.get("x2_goes_on"))
here = os.path.dirname(os.path.abspath(__file__))
extra = json.load(open(os.path.join(here, "..", "d368_fresh", "decision_d367.json")))["extra"]
if x1:
    extra = dict(extra, recency_period=6)
if x2:
    extra = dict(extra, write_gate="successor")
decision = {"arm": "FS4RXOSTPW" if x2 else ("FS4RXOSTP" if x1 else "FS4RXOST"), "x1_goes": x1, "x2_goes": x2,
            "depth8_claimed": bool(x2 and verdict.get("depth8_claimed")), "scaffold": ["write_gate"] if x2 else [],
            "d379_verdict": verdict or None, "extra": extra,
            "source": "judge_d376.py (DESIGN 11.146) and judge_d379.py (11.147)"}
json.dump(decision, open(out, "w"), indent=1)
print(json.dumps({k: v for k, v in decision.items() if k not in ("extra", "d379_verdict")}))

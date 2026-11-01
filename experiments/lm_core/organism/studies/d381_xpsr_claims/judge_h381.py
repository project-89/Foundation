"""d381 Part H (DESIGN 11.165; carried from d380 (11.163); the lines of d377's Part H, 11.148): the history world on FRESH seeds 731-738, exact kernel, the arm of decision_d381.json.
Written before the run. A missing run counts as a miss.
  H1 Michael's case (DEPTH 2, d370's F1): targets >= 0.85 on at least 6 of 8 seeds; SHUFFLED and FROZEN <= 0.40 on
     every seed; the no-history learner <= 0.40 on every seed.
  H2 four back (DEPTH 4, d370's F2): targets >= 0.85 on at least 6 of 8; nulls <= 0.40 on every seed.
  H3 six back (DEPTH 6; claimed only if the arm carries recency_period, FS4RXOSTP or FS4RXOSTPW, reported otherwise):
     targets >= 0.85 on at least 6 of 8; nulls <= 0.40 on every seed; contexts and fillers >= 0.95 on every seed.
  H4 eight back (DEPTH 8; claimed only if decision_d381.json says depth8_claimed, i.e. 11.164's EXTENDS line held on
     the development seeds; reported otherwise): H3's lines. With XPBC the write gate is physical (11.155), so H3 and
     H4, if earned, carry no scaffold gate.
usage: python3 judge_h381.py H_DIR DECISION_JSON"""
import json
import os
import sys

d, dec = sys.argv[1], json.load(open(sys.argv[2]))
SEEDS = tuple(range(731, 739))


def load(name):
    p = os.path.join(d, name)
    return json.load(open(p)) if os.path.exists(p) else None


def row(depth):
    rs = [load(f"H_d{depth}_{s}.json") for s in SEEDS]
    t = [None if r is None else r["eval"]["target"] for r in rs]
    nul = [None if r is None else max(r["shuffled"]["target"], r["frozen"]["target"]) for r in rs]
    easy = [None if r is None else min(r["eval"]["context"], r["eval"].get("filler", 1.0)) for r in rs]
    n85 = sum(x is not None and x >= 0.85 for x in t)
    nulls_ok = all(x is not None and x <= 0.40 for x in nul)
    easy_ok = all(x is not None and x >= 0.95 for x in easy)
    f = lambda xs: " ".join("  -  " if x is None else f"{x:.2f}" for x in xs)
    print(f"DEPTH {depth}: targets {f(t)} | >= 0.85 on {n85}/8 | nulls max {f(nul)} | contexts/fillers min {f(easy)}")
    return n85, nulls_ok, easy_ok


print(f"== d381 Part H, {dec['arm']}, FRESH seeds {SEEDS[0]}-{SEEDS[-1]}, exact kernel"
      + (f" (scaffold present: {', '.join(dec['scaffold'])})" if dec.get("scaffold") else ""))
n2, nl2, _ = row(2)
o1 = [load(f"O1_d2_{s}.json") for s in SEEDS]
o1_ok = all(r is not None and r["eval"]["target"] <= 0.40 for r in o1)
print("no-history learner, DEPTH 2: " + " ".join("  -  " if r is None else f"{r['eval']['target']:.2f}" for r in o1))
h1 = n2 >= 6 and nl2 and o1_ok
print(f"H1 {'HOLDS' if h1 else 'FAILS'}")
n4, nl4, _ = row(4)
h2 = n4 >= 6 and nl4
print(f"H2 {'HOLDS' if h2 else 'FAILS'}")
n6, nl6, e6 = row(6)
h3 = n6 >= 6 and nl6 and e6
print(f"H3 {'HOLDS' if h3 else 'FAILS'}" + ("" if "recency_period" in dec["extra"] else " (reported only: no cue-time window)"))
n8, nl8, e8 = row(8)
h4 = n8 >= 6 and nl8 and e8
print(f"H4 {'HOLDS' if h4 else 'FAILS'}" + ("" if dec.get("depth8_claimed") else " (reported only: DEPTH 8 not claimed by d379's rule)"))

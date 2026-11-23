"""Post hoc (continued): where the idle count comes from. The reader takes its counters from the law file's last checkpoint.
(10) FK, PK, B: from that checkpoint: cycle_idle_learns; cycle_idle_tunes; outcome_lit_none; no_accept; sibling_none; and
     whether idle == tunes + none lit. Then which counters differ between the law file's last checkpoint and the run's JSON.
usage: posthoc_355d.py D1354 D1352"""
import json, sys
r54, r52 = (a + "/runs" for a in sys.argv[1:3])
L = {f"B107_t{t}": r52 for t in (0, 1, 2)} | {f"B107_t{t}": r54 for t in (3, 4)}
L |= {f"{a}107_t{t}": r54 for a in ("FK", "PK") for t in range(6)}
for n in sorted(L, key=lambda s: (["B", "FK", "PK"].index(s.split("107")[0]), s)):
    law = json.load(open(f"{L[n]}/{n}.json.law.json")); s = law["checkpoints"][-1]["stats"]; j = json.load(open(f"{L[n]}/{n}.json"))["stats"]
    a, b, c = s.get("cycle_idle_learns", 0), s.get("cycle_idle_tunes", 0), s.get("outcome_lit_none", 0)
    diff = sorted(k for k in set(s) | set(j) if s.get(k) != j.get(k))
    print(f"   {n}: idle {a}; tunes {b}; none lit {c}; no_accept {s.get('no_accept', 0)}; sibling_none {s.get('sibling_none', 0)}; "
          f"idle == tunes + none lit: {a == b + c}; idle - tunes = {a - b}; differ from the JSON: {diff[:6] or 'nothing'}")

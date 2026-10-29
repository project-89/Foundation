"""d358: read trace_dead.py's output. For each B trained context: who answered its training trials, how many failed,
which of the sibling search's three conditions held on the failures (sure, unproven, recent), and what the failures
triggered; then the first trials of the dead context in order. Also checks the replay against the stored run.
usage: python3 read_dead.py TRACE_JSON [STORED_RESULT_JSON]"""
import json
import sys
from collections import Counter

T = json.load(open(sys.argv[1]))
ev, rows, K = T["eval"], T["rows"], 8
if len(sys.argv) > 2:
    S = json.load(open(sys.argv[2]))["eval"]
    same = all(abs(S[k] - ev[k]) < 1e-12 for k in ("A", "B_trained", "B_held")) and S["by_combo"] == ev["by_combo"]
    print(f"replay equals the stored run: {same}")
print(f"seed {T['seed']} {T['partition']}: A {ev['A']:.3f} B trained {ev['B_trained']:.3f} B held {ev['B_held']:.3f}")
for c in T["trained_b"]:
    rs = [r for r in rows if r["t"] == "B" and r["c"] == c]
    fails = [r for r in rs if not r["ok"]]
    q = len(rs) // 4
    acc = [sum(r["ok"] for r in rs[i * q:(i + 1) * q]) / max(q, 1) for i in range(4)]
    cond = Counter((r["sure"], r["unproven"], r["recent"]) for r in fails)
    evs = Counter()
    for r in fails:
        evs.update(r["ev"])
    who = Counter(r["m"] for r in rs)
    late = Counter(r["m"] for r in rs[-q:])
    print(f"  B context {c} (class {rs[0]['cls']}): eval {ev['by_combo'][f'{c}_{K + 1}']:.2f} by {ev['who'][f'{c}_{K + 1}']}; "
          f"training by quarters {' '.join(f'{x:.2f}' for x in acc)}; answered by {dict(who.most_common(5))}, last quarter "
          f"{dict(late.most_common(3))}")
    print(f"    {len(fails)} failures; (sure, unproven, recent) on failures {dict(cond)}; events {dict(evs)}")
dead = [c for c in T["trained_b"] if ev["by_combo"][f"{c}_{K + 1}"] <= 0.25]
for c in dead:
    rs = [r for r in rows if r["t"] == "B" and r["c"] == c]
    print(f"  DEAD context {c}: first 40 training trials (m ok conf r gain sure/unproven/recent age events):")
    for r in rs[:40]:
        f = lambda x: "-" if x is None else f"{x:+.2f}"
        flags = "".join("Y" if r[k] else "." for k in ("sure", "unproven", "recent"))
        print(f"    #{r['i']:5d} m {r['m']:3d}->{r['learned_on']:3d} ok {r['ok']} conf {f(r['conf'])} r {f(r['r'])} "
              f"gain {f(r['gain'])} {flags} age {r['age']:6.1f} {r['ev']}")
    owners = Counter(r["m"] for r in rs)
    for m, _ in owners.most_common(3):
        mine = [r for r in rows if r["m"] == m]
        print(f"    memory {m}: answers {Counter((r['t'], r['c']) for r in mine).most_common(6)}")

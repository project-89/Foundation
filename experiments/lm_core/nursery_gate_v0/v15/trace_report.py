"""Classify each A cue's near-copy loss from a d204 trace (trace_arms.LifecycleTraceMixin output).
argv: TRACE_JSON [TRACE_JSON ...]
For A cue i (paired near-copy S_i = the i-th S cue):
  home registers  = registers that committed A_i's action on an A_i presentation during A training;
  at the A-after-S evaluation each wrong A_i presentation is classed by the read's branch and answering register:
    store      the store/index branch answered wrongly
    novel      no committed register qualified (the memory is gone from the registers)
    home-over  a home register answered, holding S_i's action (overwritten: 'changed' / supersede)
    capture    a non-home register holding S_i's action answered, and it was first carved on an A_i presentation
    s-reg      a non-home register holding S_i's action answered, carved on an S_i presentation (read competition)
    other      anything else
and the S-phase events on the home registers are listed."""
import json
import sys
from collections import Counter, defaultdict


def report(path):
    d = json.load(open(path))
    eps, evals = d["episodes"], d["evals"]
    A, S = d["sets"]["A"], d["sets"]["S"]
    rule = {int(k): v for k, v in d["rule"].items()}
    pair = {a: s for a, s in zip(A, S)}
    t_s = min((e[0] for e in eps if e[1] in S), default=None)
    first_carve, home = {}, defaultdict(set)
    s_events = defaultdict(list)
    for t, cue, w, a, r, ev in eps:
        for x in ev:
            if x[0] == "free":
                first_carve.pop(x[1], None)
            if x[0] == "carve":
                first_carve[x[1]] = (cue, t)
            if x[0] == "n" and x[1] == "recycled" and w >= 0:     # repurposed within the episode (no free/carve seen)
                first_carve[w] = (cue, t)
            if x[0] == "commit" and cue in A and x[2] == rule[cue] and (t_s is None or t < t_s):
                home[cue].add(x[1])
        if t_s is not None and t >= t_s:
            for x in ev:
                if x[0] in ("act", "uncommit", "free", "commit") and any(x[1] in home[c] for c in A):
                    s_events[x[1]].append((t, cue, x))
                if x[0] == "n" and w >= 0 and any(w in home[c] for c in A):
                    s_events[w].append((t, cue, x))
    post = [e for e in evals if t_s is not None and e["clock"] >= t_s]
    a_eval = [e for e in post if sum(1 for r in e["rows"] if r[0] in A) > len(e["rows"]) / 2]
    print(f"== {path}  (S phase from clock {t_s}; {len(a_eval)} A-after-S eval calls)")
    for a_cue in A:
        rows = [r for e in a_eval for r in e["rows"] if r[0] == a_cue]
        if not rows:
            continue
        wrong = [r for r in rows if r[1] != r[2]]
        cls = Counter()
        for cue, ans, truth, branch, b, drv, phys, mem, nq in wrong:
            if branch == "store":
                cls["store"] += 1
            elif branch == "novel":
                cls["novel"] += 1
            elif b in home[a_cue] and mem == rule[pair[a_cue]]:
                cls["home-over"] += 1
            elif b not in home[a_cue] and mem == rule[pair[a_cue]]:
                fc = first_carve.get(b, (None, None))[0]
                cls["capture" if fc == a_cue else "s-reg"] += 1
            else:
                cls["other"] += 1
        acc = 1 - len(wrong) / len(rows)
        print(f"A{a_cue} (S{pair[a_cue]}): acc {acc:.2f} home {sorted(home[a_cue])} wrong {dict(cls)}")
        if acc < 0.75:
            for v in sorted(home[a_cue]):
                for t, cue, x in s_events.get(v, [])[:8]:
                    print(f"     reg {v} t{t} cue {cue}: {x}")


for p in sys.argv[1:]:
    report(p)

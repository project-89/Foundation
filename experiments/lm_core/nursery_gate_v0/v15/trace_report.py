"""Classify each A cue's near-copy loss from a d204 trace (trace_arms.LifecycleTraceMixin output).
argv: TRACE_JSON [TRACE_JSON ...]
Phases come from the evaluation clocks (A training ends at the first recorded evaluation). Identities come from the
nearest cue code, mapped to the phase's set (an A presentation nearest to its own near copy's code is still A).
For A cue i (paired near-copy S_i = the i-th S cue):
  home registers  = registers that committed A_i's action on an A_i presentation during A training;
  at the A-after-S evaluation each wrong A_i presentation is classed by the read's branch and answering register:
    store      the store/index branch answered wrongly
    novel      no committed register qualified (the memory is gone from the registers)
    home-over  a home register answered, holding S_i's action (overwritten: 'changed' / supersede)
    capture    a non-home register holding S_i's action answered, and it was last carved on an A_i presentation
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
    to_a = {s: a for a, s in zip(A, S)}
    t_s = min((e["clock"] for e in evals if e["clock"] > 0), default=None)

    def phase_id(cue, t):
        if t_s is not None and t > t_s:
            return pair.get(cue, cue)            # S phase: an A-nearest presentation is its S copy
        return to_a.get(cue, cue)                # A phase: an S-nearest presentation is its A original

    first_carve, home = {}, defaultdict(set)
    s_events = defaultdict(list)
    for t, cue, w, a, r, ev in eps:
        cue = phase_id(cue, t)
        for x in ev:
            if x[0] == "free":
                first_carve.pop(x[1], None)
            if x[0] == "carve":
                first_carve[x[1]] = (cue, t)
            if x[0] == "n" and x[1] == "recycled" and w >= 0:
                first_carve[w] = (cue, t)
            if x[0] == "commit" and cue in A and x[2] == rule[cue] and (t_s is None or t <= t_s):
                home[cue].add(x[1])
        if t_s is not None and t > t_s:
            for x in ev:
                hv = [x[1]] if x[0] in ("act", "uncommit", "free", "commit") else ([w] if x[0] == "n" else [])
                for v in hv:
                    if any(v in home[c] for c in A):
                        s_events[v].append((t, cue, x))
    a_eval = [e for e in evals if t_s is not None and e["clock"] > t_s
              and sum(1 for r in e["rows"] if r[0] in A or r[0] in S) > 0
              and sum(1 for r in e["rows"] if to_a.get(r[0], r[0]) in A and r[2] == rule[to_a.get(r[0], r[0])]) > 0]
    # an A evaluation: truth equals the A rule for most rows
    a_eval = [e for e in a_eval if sum(1 for r in e["rows"] if r[2] == rule.get(to_a.get(r[0], r[0]))) > len(e["rows"]) / 2]
    print(f"== {path}  (A training ends at clock {t_s}; {len(a_eval)} A-after-S eval calls)")
    for a_cue in A:
        rows = [r for e in a_eval for r in e["rows"] if to_a.get(r[0], r[0]) == a_cue]
        if not rows:
            continue
        wrong = [r for r in rows if r[1] != rule[a_cue]]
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
                cls[f"other(b{b},mem{mem})"] += 1
        acc = 1 - len(wrong) / len(rows)
        print(f"A{a_cue} (S{pair[a_cue]}): acc {acc:.2f} n {len(rows)} home {sorted(home[a_cue])} wrong {dict(cls)}")
        if acc < 0.8:
            for v in sorted(home[a_cue]):
                for t, cue, x in s_events.get(v, [])[:10]:
                    print(f"     reg {v} t{t} cue {cue}: {x}")
            bs = Counter(r[4] for r in wrong)
            for b, n in bs.most_common(3):
                fc = first_carve.get(b)
                print(f"     answering reg {b}: {n} wrong; last carved on cue {fc[0] if fc else None} at t{fc[1] if fc else None}")


for p in sys.argv[1:]:
    report(p)

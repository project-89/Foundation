"""d361 reader (DESIGN 11.133): a new cue's errors in the many-cues world, from trace_seq.py's JSON.

A new target's 4 class answers are a permutation of the 4 actions, so every wrong action is some other class's answer.
Each failed learning trial of a new target is put in one class, by the answering register m's own history on this
target (rewards before this trial):
  none        no register was accepted (nothing answered)
  search      m has no reward on this target yet (a newborn or an explorer)
  carried     m's latest reward on this target was in another class, and it was never rewarded in this one
              (a generalist that never split)
  overwritten m's latest reward was in another class, after a reward in this one (a generalist rewritten class
              by class)
  lost        m's latest reward on this target was in THIS class, and it answers wrong anyway (weak binding)
and, for each failure, whether m was sure (confidence >= the sure line), the sibling search's other two conditions,
and what the failure did (sibling search: newborn / existing / none; split; gate opened).
Also: per (target, class), the learning trial of the first success and the rewarded trials in that class before its
evaluation first reaches 0.75 (and stays there to the end of the target's learning): "successes to bind".
usage: python3 read_seq.py TRACE.json [TRACE.json ...]"""
import json
import sys
from collections import Counter, defaultdict

import numpy as np


def read(path):
    d = json.load(open(path))
    K = d["K"]
    print(f"== {path.split('/')[-1]}: seed {d['seed']}, target 0 last quarter {d['target0_last_quarter']:.3f}, final "
          + " ".join(f"{k}:{v:.2f}" for k, v in d["final"].items()) + f", in use {d['in_use']}")
    rows = d["rows"]
    agg = Counter()
    for tinfo in d["targets"]:
        j = tinfo["target"]
        mine = [r for r in rows if r["learning"] == j and r["new"]]
        hist = defaultdict(list)                       # m -> [(cls, action)] rewarded for target j so far
        cat, sure_f, sib, ev_f = Counter(), Counter(), Counter(), Counter()
        regs = defaultdict(Counter)                    # m -> classes it answered in
        rewarded_regs = defaultdict(set)               # m -> classes it was rewarded in
        first_ok = {}                                  # class -> the target's learning trial of its first success
        n_ok_cls = Counter()
        for i, r in enumerate(mine):
            m, k = r["m"], r["cls"]
            regs[m][k] += 1
            if r["ok"]:
                hist[m].append((k, r["action"]))
                rewarded_regs[m].add(k)
                first_ok.setdefault(k, i + 1)
                n_ok_cls[k] += 1
            else:
                if not r["accepted"]:
                    c = "none"
                elif not hist[m]:
                    c = "search"
                elif hist[m][-1][0] == k:
                    c = "lost"
                elif any(kk == k for kk, _ in hist[m]):
                    c = "overwritten"
                else:
                    c = "carried"
                cat[c] += 1
                sure_f["sure" if r["sure"] else "unsure"] += 1
                if r["sure"]:
                    sib[("unproven" if r["unproven"] else "proven") + "/" + ("recent" if r["recent"] else "stale")] += 1
                for e in ("sibling_new", "sibling_existing", "sibling_none", "context_splits", "phys_gate_opened"):
                    if r["ev"].get(e):
                        ev_f[e] += 1
        # successes to bind: per class, rewarded trials before the eval of this target first reaches 0.75 in the class
        # and stays >= 0.75 through the last block
        ev = [e for e in d["evals"] if e["target"] == j]
        by_block = {}
        for e in ev:
            acc = defaultdict(list)
            for c, reg, a, ok in e["who"]:
                acc[c % 4].append(ok)
            by_block[e["block"]] = {k: float(np.mean(v)) for k, v in acc.items()}
        bind = {}
        for k in range(4):
            blocks = sorted(by_block)
            good = [b for b in blocks if all(by_block[bb].get(k, 0) >= 0.75 for bb in blocks if bb >= b)]
            if good:
                b0 = good[0]
                bind[k] = sum(1 for r in mine if r["cls"] == k and r["ok"] and r["block"] <= b0)
            else:
                bind[k] = None
        nfail = sum(cat.values())
        print(f"  target {j}: errors {tinfo['errors']}/{len(mine)}, curve " + " ".join(f"{x:.2f}" for x in tinfo["curve"]))
        print(f"    failures: " + ", ".join(f"{c} {cat[c]} ({cat[c] / max(nfail, 1):.0%})" for c in
                                            ("search", "carried", "overwritten", "lost", "none"))
              + f"; sure {sure_f['sure']} ({sure_f['sure'] / max(nfail, 1):.0%}) [" + ", ".join(
                  f"{k} {v}" for k, v in sorted(sib.items())) + "]")
        print(f"    failure events: " + ", ".join(f"{k} {v}" for k, v in sorted(ev_f.items())))
        span = sorted(((m, sorted(rewarded_regs[m]), sum(regs[m].values())) for m in regs), key=lambda x: -x[2])
        print(f"    registers answering: {len(regs)}; (register, classes rewarded, trials): "
              + " ".join(f"({m} {''.join(map(str, ks)) or '-'} {n})" for m, ks, n in span[:8]))
        print(f"    first success (trial) {dict(sorted(first_ok.items()))}; successes per class "
              f"{dict(sorted(n_ok_cls.items()))}; successes to bind (eval >= 0.75 to the end) "
              f"{bind}; last eval by class " + " ".join(f"{k}:{v:.2f}" for k, v in sorted(by_block[max(by_block)].items())))
        agg.update({"fail_" + c: v for c, v in cat.items()})
        agg.update({"sure_" + c: v for c, v in sure_f.items()})
        agg.update({"ev_" + c: v for c, v in ev_f.items()})
        agg["trials"] += len(mine)
        agg["errors"] += tinfo["errors"]
        agg["registers"] += len(regs)
        agg["bound"] += sum(1 for v in bind.values() if v is not None)
        agg["bind_succ"] += sum(v for v in bind.values() if v is not None)
    n = agg["errors"]
    print(f"  ALL new targets: errors {n}/{agg['trials']}; search {agg['fail_search'] / n:.0%}, carried "
          f"{agg['fail_carried'] / n:.0%}, overwritten {agg['fail_overwritten'] / n:.0%}, lost {agg['fail_lost'] / n:.0%}, none {agg['fail_none'] / n:.0%}; sure at "
          f"failure {agg['sure_sure'] / n:.0%}; sibling new/existing/none {agg['ev_sibling_new']}/"
          f"{agg['ev_sibling_existing']}/{agg['ev_sibling_none']}, splits {agg['ev_context_splits']}, gates "
          f"{agg['ev_phys_gate_opened']}; registers per target {agg['registers'] / len(d['targets']):.1f}; classes bound "
          f"{agg['bound']}/{4 * len(d['targets'])}, successes to bind (mean over bound) "
          f"{agg['bind_succ'] / max(agg['bound'], 1):.1f}")
    return agg


for p in sys.argv[1:]:
    read(p)

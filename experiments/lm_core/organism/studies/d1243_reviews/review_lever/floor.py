"""Passive: decompose the accept-nothing count by stretch using the checkpoint counters already saved (law.json).
No dynamics. Reads d1233/runs, d1215/runs_ks."""
import json
import numpy as np

D = "/Users/parzival/workspace/foundation-runs/d1233/runs"
LAD = "/Users/parzival/workspace/foundation-runs/d1215/runs_ks"
LEVER = [f"KL32_{s}_t{t}" for s in (105, 106) for t in (3, 4, 5)]
NEW = [f"HZ32_{s}_t4" for s in (105, 106)]
OLDHZ = [f"HZ32_{s}_t3" for s in (105, 106)]
OLDL = [f"L32_{s}_t{t}" for s in (105, 106) for t in (0, 1, 2)]
MARKS = [24, 48, 96, 160, 256, 384, 512]
KEYS = ["searches", "no_accept", "sibling_failures", "recruit_none", "recruits_new", "recruits_existing",
        "novelty_races", "born_novelty", "born_open", "born_race", "born_recruit", "carved_events", "tune_runs",
        "lit_writes", "resets", "familiar", "guard_unlit", "eg_refile_none"]


def law(n):
    folder = D if n in LEVER + NEW else LAD
    return {int(c["P"]): c for c in json.load(open(f"{folder}/{n}.json.law.json"))["checkpoints"]}


def deltas(L, key):
    out, prev = [], 0
    for P in MARKS:
        if P not in L:
            out.append(None)
            continue
        v = L[P]["stats"].get(key, 0)
        out.append(v - prev)
        prev = v
    return out


rows = {}
for n in LEVER + NEW + OLDHZ + OLDL:
    L = law(n)
    marks = [P for P in MARKS if P in L]
    pres = [16 * 33 * (P - p0) for p0, P in zip([0] + marks, marks)]
    d = {k: deltas(L, k) for k in KEYS}
    rows[n] = (marks, pres, d)
    print(f"\n{n}")
    print("   stretch      " + " ".join(f"{P:>7d}" for P in marks))
    print("   presentations" + " ".join(f"{x:>7d}" for x in pres))
    print("   extra search " + " ".join(f"{(d['searches'][i] or 0) - pres[i]:>7d}" for i in range(len(marks))))
    for k in KEYS[1:]:
        vals = [d[k][i] for i in range(len(marks))]
        if any(v for v in vals):
            print(f"   {k:<13s}" + " ".join(f"{v:>7d}" if isinstance(v, int) else f"{v:>7.0f}" for v in vals))
    # main-path accept-nothing = no_accept - (recruit searches that accept nothing); recruit searches = extra searches
    na = np.array([d["no_accept"][i] for i in range(len(marks))], float)
    rn = np.array([d["recruit_none"][i] for i in range(len(marks))], float)
    print("   no_accept - recruit_none (upper bound on main-path accept-nothing):",
          " ".join(f"{x:.0f}" for x in na - rn))

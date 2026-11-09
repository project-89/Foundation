"""11.215 PG (DESIGN 11.215, the physics gate at K = 32): THE GATE'S MEASURES on one K = 32 probe run
(studies/d1215_k32/run_probe.py: OUT.json, OUT.json.trace.npz, OUT.json.probe.json). Writes OUT.json.pg.json.

- PG-CAP, THE SUBSTRATE'S SIZE: the slots in use after every training presentation (the trace's pres) and at the end,
  against the body's registers (128). The substrate never fills when the largest is at most registers - 1.
- PG-RACE, RaceOrderCertificate AT A GAIN LEAD OF 3/20, measured as studies/d1214_erosion/scratch/order_cert.py measures
  it on the ladder (its definitions, in the K-context world's records):
  - the target's FAMILY: the slots that won at least two of its training target presentations;
  - a home's CLASS: the context class (context mod 4) it most often answered right in training, from the training's
    second half where it answered right there, else from the whole;
  - at each evaluation target onset with a right-class home (class = the context's class): the best right-class home's
    bar gain against every wrong-class home's (the bar gain of the onset's match m: 17/20 + 11/20 lift - 1/4 drop,
    lift = clip((m - 3/20)/(3/20)), drop = clip((-m - 3/20)/(3/20)));
  - P(lead) = the share of those onsets where the lead is at least 3/20; q = the share of right-class winners that
    answer right; n_W = the mean count of wrong-class homes at those onsets;
  - THE BOUND: max(0, q (P(lead) - n_W Phi(-rho))), rho = D0 k gamma sqrt(2/9) / sqrt(1/5) with D0 = 31.5 and
    k = 0.71 (order_race_as_built's receipts; at gamma = 3/20, Phi(-rho) = 2.0e-4, within the theorem's 1/2500).
- Reported: the family's race price n_W Phi(-rho); P(lead) at gains 0.10, 0.15 and 0.25 with their bounds; the
  accuracy; the share of onsets won by a right-class home; the onsets without a right-class home; memories per target
  (the evaluation's registers, as the JSON) against SiblingSearch's 4; homes answering each (class, target) unit right
  in the evaluation; family sizes.
usage: race_k32.py OUT.json [...]"""
import json
import math
import sys
from collections import Counter, defaultdict

import numpy as np

D0, KEY = 31.5, 0.71
GAMMA = 0.15
GAPS = (0.10, 0.15, 0.25)


def gain_bar(m):
    lift = np.clip((m - 0.15) / 0.15, 0.0, 1.0)
    drop = np.clip((-m - 0.15) / 0.15, 0.0, 1.0)
    return 0.85 + 0.55 * lift - 0.25 * drop


def Phi(x):
    return 0.5 * math.erfc(-x / math.sqrt(2.0))


def flip(g):
    return Phi(-(D0 * KEY * g) * math.sqrt(2.0 / 9.0) / math.sqrt(1.0 / 5.0))


def measure(run):
    js = json.load(open(run))
    pj = json.load(open(run + ".probe.json"))
    d = np.load(run + ".trace.npz")
    pres, rows, M = d["pres"].astype(int), d["rows"].astype(int), d["match"].astype(float)
    K, R = int(js["K"]), int(pj["registers"])
    n_trials = int(pres[:, 0].max()) + 1
    ctx = {int(x[0]): int(x[2]) for x in pres[pres[:, 1] == 0]}
    tg = pres[pres[:, 1] == 1]
    fam = {int(t): {int(h) for h, n in Counter(tg[tg[:, 2] == t, 3].tolist()).items() if n >= 2}
           for t in np.unique(tg[:, 2])}
    cls = {}
    for part in (tg[:, 0] >= n_trials // 2, np.ones(len(tg), bool)):
        ans = defaultdict(Counter)
        for x in tg[part]:
            if x[4]:
                ans[(int(x[2]), int(x[3]))][ctx[int(x[0])] % 4] += 1
        for key, v in ans.items():
            cls.setdefault(key, v.most_common(1)[0][0])
    lead = defaultdict(list)
    nW, rwin, qv, none_right = [], [], [], 0
    for i in range(len(rows)):
        c, t, w, ok = int(rows[i, 0]), int(rows[i, 1]), int(rows[i, 3]), int(rows[i, 5])
        homes = [h for h in fam.get(t, ()) if (t, h) in cls]
        right = [h for h in homes if cls[(t, h)] == c % 4]
        wrong = [h for h in homes if cls[(t, h)] != c % 4]
        if not right:
            none_right += 1
            continue
        nW.append(len(wrong))
        gr = max(gain_bar(M[i, h]) for h in right)
        gw = max((gain_bar(M[i, h]) for h in wrong), default=0.0)
        for g in GAPS:
            lead[g].append(gr - gw >= g - 1e-12)
        rwin.append(w in right)
        if w in right:
            qv.append(ok)
    q = float(np.mean(qv)) if qv else float("nan")
    nw = float(np.mean(nW)) if nW else float("nan")
    p_lead = {str(g): float(np.mean(lead[g])) for g in GAPS}
    bounds = {str(g): max(0.0, q * (p_lead[str(g)] - nw * flip(g))) for g in GAPS}
    serve = defaultdict(set)                       # homes answering each (class, target) unit right in the evaluation
    for x in rows:
        if x[5]:
            serve[(int(x[0]) % 4, int(x[1]))].add(int(x[3]))
    in_use_train = pres[:, 5]
    out = {"run": run.split("/")[-1], "seed": int(js["seed"]), "K": K, "registers": R,
           "accuracy": float(rows[:, 5].mean()) if len(rows) else None,
           "eval_target": js["eval"]["target"], "eval_context": js["eval"]["context"],
           "nulls": [js["shuffled"]["target"], js["frozen"]["target"]],
           "cap": {"max_in_use_training": int(in_use_train.max()), "in_use_end": int(js["in_use"]),
                   "never_full": bool(int(in_use_train.max()) <= R - 1 and int(js["in_use"]) <= R - 1),
                   "headroom": int(R - max(int(in_use_train.max()), int(js["in_use"]))),
                   "split_no_room": int(js["stats"].get("split_no_room", 0)),
                   "evictions": int(js["stats"].get("evictions", 0))},
           "race": {"gamma": GAMMA, "onsets": int(len(rows)), "onsets_without_right_home": none_right,
                    "q": q, "n_W": nw, "p_lead": p_lead, "bound": bounds, "bound_at_gamma": bounds[str(GAMMA)],
                    "flip_per_wrong_home": {str(g): flip(g) for g in GAPS},
                    "family_price": nw * flip(GAMMA), "right_class_wins": float(np.mean(rwin)) if rwin else None},
           "families": {"memories_per_target": js["memories_per_target"],
                        "family_size": {str(t): len(v) for t, v in fam.items()},
                        "homes_per_unit": sorted((len(v) for v in serve.values()), reverse=True),
                        "lean_ideal_per_target": 4},
           "probe": {"one_respond_each": pj["one_respond_each"], "max_answer_column": pj["max_answer_column"]}}
    with open(run + ".pg.json", "w") as f:
        json.dump(out, f, indent=1)
    return out


if __name__ == "__main__":
    for run in sys.argv[1:]:
        o = measure(run)
        r = o["race"]
        print(f"{o['run']}: target {o['eval_target']:.3f}; cap max in use {o['cap']['max_in_use_training']} of "
              f"{o['registers']} (never full {o['cap']['never_full']}); race q {r['q']:.3f} n_W {r['n_W']:.1f} "
              f"P(lead>=0.15) {r['p_lead']['0.15']:.3f} bound {r['bound_at_gamma']:.3f} price {r['family_price']:.4f}; "
              f"memories {o['families']['memories_per_target']} families {o['families']['family_size']}")

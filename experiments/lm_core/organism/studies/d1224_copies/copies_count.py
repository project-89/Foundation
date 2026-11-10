"""11.224, the passive count (Michael's ruling of 2026-11-10, proposal 3): what the homes of a target's family are on
the 18 saved ladder runs, by depth. Reads the saved traces and run files only; runs no organism.

A target's family at checkpoint P: the homes that won at least 2 of its training presentations up to P (the judge's
rule). FOREIGN: most of the home's training wins up to P are for another cue. A home's class: the context class it
most often answered right for that target (second half of training first, as judge_1214.links); NO CLASS if it never
answered right. Kinds of a home with a class, by 11.218's rule on the checkpoint's evaluation rows: LIVE if its mean
match on its own class's contexts is at least +0.30, DARK if at most -0.15, MIXED otherwise.

usage: python3 copies_count.py RUNS_DIR OUT_JSON [NAME ...]      (no names = the 18 ladder runs)"""
import json
import os
import sys
from collections import Counter, defaultdict

import numpy as np

LADDER = [f"L{D}_{s}_t{t}" for D in (16, 24, 32) for s in (105, 106) for t in (0, 1, 2)]
LIVE, DARK = 0.30, -0.15


def count(run, P):
    js, law = json.load(open(run)), json.load(open(run + ".law.json"))
    d = np.load(run + ".trace.npz")
    depth = int(law["depth"])
    pres = d["pres"]
    n = 16 * P
    pres = pres[(pres[:, 0] < n) & (pres[:, 3] >= 0)]
    tg = pres[pres[:, 1] == depth]
    ok = np.asarray(js["train_curve"], int)[tg[:, 0]]
    ctx_of = pres[pres[:, 1] == 0]
    ctx_cue = dict(zip(ctx_of[:, 0].tolist(), ctx_of[:, 2].tolist()))
    c_tr = np.array([ctx_cue.get(int(x), -1) for x in tg[:, 0]])
    by_home = defaultdict(Counter)
    for cue, h in zip(pres[:, 2].tolist(), pres[:, 3].tolist()):
        by_home[h][cue] += 1
    rows, M = d[f"ck{P}_rows"].astype(int), d[f"ck{P}_match"].astype(float)
    ctx, tgt, win, okv = rows[:, 0], rows[:, 1], rows[:, 3], rows[:, 5]
    homes = []
    for t in np.unique(tg[:, 2]).tolist():
        mine = tg[:, 2] == t
        wins = Counter(tg[mine, 3].tolist())
        for h, w in sorted(wins.items()):
            if w < 2:
                continue
            sel = mine & (tg[:, 3] == h)
            rec = dict(t=t, home=h, wins=w, rewarded=int(ok[sel].sum()), first=float(tg[sel, 0].min() / n),
                       last=float(tg[sel, 0].max() / n), serves=int(np.sum((tgt == t) & (win == h))),
                       foreign=by_home[h].most_common(1)[0][0] != t)
            cls = None
            for part in (sel & (tg[:, 0] >= n // 2), sel):
                a = Counter((c_tr[part & (ok > 0) & (c_tr >= 0)] % 4).tolist())
                if a:
                    cls = a.most_common(1)[0][0]
                    break
            rec["cls"] = cls
            if rec["foreign"]:
                rec["kind"] = "foreign"
            elif cls is None:
                rec["kind"] = "no class"
            else:
                own = M[(tgt == t) & (ctx % 4 == cls), h]
                rec["own"] = float(own.mean())
                rec["oth"] = float(M[(tgt == t) & (ctx % 4 != cls), h].mean())
                rec["kind"] = "live" if rec["own"] >= LIVE else "dark" if rec["own"] <= DARK else "mixed"
            homes.append(rec)
    return dict(depth=depth, P=P, acc=float(okv.mean()), n_targets=int(len(np.unique(tg[:, 2]))),
                in_use=int(len(by_home)), homes=homes)


def summary(c):
    """Per target: homes by kind, units (target, class) with a live home, live homes beyond the first of a unit."""
    k = Counter(h["kind"] for h in c["homes"])
    units = defaultdict(lambda: Counter())
    for h in c["homes"]:
        if h["kind"] in ("live", "dark", "mixed"):
            units[(h["t"], h["cls"])][h["kind"]] += 1
    nt = c["n_targets"]
    out = {x: k.get(x, 0) / nt for x in ("live", "dark", "mixed", "no class", "foreign")}
    out["family"] = (len(c["homes"]) - k.get("foreign", 0)) / nt
    out["units"] = len(units) / nt
    out["units_live"] = sum(1 for u in units.values() if u["live"] > 0) / nt
    out["extra_live"] = sum(max(0, u["live"] - 1) for u in units.values()) / nt
    out["serving"] = sum(1 for h in c["homes"] if h["serves"] > 0 and h["kind"] != "foreign") / nt
    return out


def main(argv):
    runs_dir, out_json, names = argv[0], argv[1], (argv[2:] or LADDER)
    table = []
    for name in names:
        f = os.path.join(runs_dir, name + ".json")
        cks = [int(x) for x in np.load(f + ".trace.npz")["checkpoints"]]
        for P in cks:
            c = count(f, P)
            c.update(name=name, s=int(name.split("_")[1]), summary=summary(c))
            table.append(c)
        print(name, "counted at", cks, flush=True)
    json.dump(table, open(out_json, "w"))
    print("wrote", out_json, len(table))


if __name__ == "__main__":
    main(sys.argv[1:])

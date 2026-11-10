"""Revised link lines (Michael's ruling of 2026-11-10, proposal 1): the table.
Reads only the runs it is given by name (L{D}_{seed}_t{tag}, C64d_{seed}_t{tag} or C64f_{seed}); with no names it
reads the 16-32 ladder. No 64-back file is opened unless a 64-back name is passed (not before the lines are frozen).
Per run and checkpoint: judge_1214.links' own numbers (the reference) and a per-onset copy of its race rows, checked
against the reference (top_right, win_right, step_win must agree exactly). Each run has its own random stream
(1214, depth, seed, tag), so a run's numbers do not depend on which other runs are read.
usage: python3 link_lines_table.py RUNS_DIR OUT_PREFIX [NAME ...]"""
import json
import os
import re
import sys
from collections import Counter, defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "d1213_law"))
import judge_1214 as J  # noqa: E402


def race_rows(run, P):
    """Per evaluation row of checkpoint P whose target has a family: (D-free) arrays. Mirrors judge_1214.links."""
    js, law = json.load(open(run)), json.load(open(run + ".law.json"))
    d = np.load(run + ".trace.npz")
    depth = int(law["depth"])
    pres = d["pres"]
    tg = pres[pres[:, 1] == depth]
    curve_ok = np.asarray(js["train_curve"], int)
    ctx_of = pres[pres[:, 1] == 0]
    ctx_cue = dict(zip(ctx_of[:, 0].tolist(), ctx_of[:, 2].tolist()))
    n = 16 * P
    sel = tg[:, 0] < n
    t_tr, h_tr = tg[sel, 2], tg[sel, 3]
    ok_tr = curve_ok[tg[sel, 0]]
    c_tr = np.array([ctx_cue[int(x)] for x in tg[sel, 0]])
    fam = {int(t): {int(h) for h, cnt in Counter(h_tr[t_tr == t].tolist()).items() if cnt >= 2}
           for t in np.unique(t_tr)}
    cls = {}
    for part in (tg[sel, 0] >= n // 2, np.ones(sel.sum(), bool)):
        ans = defaultdict(Counter)
        for t, h, c, okk in zip(t_tr[part], h_tr[part], c_tr[part], ok_tr[part]):
            if okk:
                ans[(int(t), int(h))][int(c) % 4] += 1
        for key, v in ans.items():
            cls.setdefault(key, v.most_common(1)[0][0])
    n_ans = Counter((int(t), int(h)) for t, h, okk in zip(t_tr, h_tr, ok_tr) if okk)
    rows = d[f"ck{P}_rows"].astype(int)
    M = d[f"ck{P}_match"].astype(float)
    ctx, tgt, win, okv = rows[:, 0], rows[:, 1], rows[:, 3], rows[:, 5]
    out = []
    nrows = 0
    for i in range(len(rows)):
        t, c = int(tgt[i]), int(ctx[i])
        if fam.get(t):
            nrows += 1
        homes = [h for h in fam.get(t, ()) if (t, h) in cls]
        if not homes:
            continue
        right = [h for h in homes if cls[(t, h)] == c % 4]
        wrong = [h for h in homes if cls[(t, h)] != c % 4]
        if not right:
            continue
        g = J.gain_bar(M[i])
        top = max(homes, key=lambda h: g[h])
        w_right = int(win[i]) in right
        step = bool(wrong) and max(g[h] for h in right) - max(g[h] for h in wrong) >= 0.25 - 1e-9
        out.append((int(top in right), int(w_right), int(step), len(homes), len(right),
                    int(n_ans.get((t, int(win[i])), 0)) if w_right else -1, int(okv[i]), t, int(win[i])))
    return np.array(out, int).reshape(-1, 9), nrows, len(rows), int(okv.sum())


LADDER = [f"L{D}_{s}_t{t}" for D in (16, 24, 32) for s in (105, 106) for t in (0, 1, 2)]


def parse(name):
    """(cell, seed, tag) of a run name."""
    m = re.fullmatch(r"(L\d+|C64d)_(\d+)_t(\d+)", name) or re.fullmatch(r"(C64f)_(\d+)", name)
    if not m:
        raise SystemExit(f"unknown run name {name}")
    g = m.groups()
    return g[0], int(g[1]), int(g[2]) if len(g) > 2 else 0


def main(argv):
    runs_dir, prefix, names = argv[0], argv[1], (argv[2:] or LADDER)
    table, onsets = [], {}
    for name in names:
        cell, s, t = parse(name)
        f = os.path.join(runs_dir, name + ".json")
        law = json.load(open(f + ".law.json"))
        D = int(law["depth"])
        rng = np.random.default_rng([1214, D, s, t])
        vok = {int(ck["P"]): J.valid(ck)[0] for ck in law["checkpoints"]}
        acc = {int(ck["P"]): ck["eval"]["target"] for ck in law["checkpoints"]}
        use = {int(ck["P"]): int(ck["in_use"]) for ck in law["checkpoints"]}
        for r in J.links(f, rng):
            P = int(r["P"])
            a, nrows, nall, nok = race_rows(f, P)
            top_r, win_r = a[:, 0].sum() / nrows, a[:, 1].sum() / nrows
            sn = int(a[:, 2].sum())
            sw = float(a[a[:, 2] == 1, 1].mean()) if sn else float("nan")
            same = (abs(top_r - r["top_right"]) < 1e-12 and abs(win_r - r["win_right"]) < 1e-12
                    and sn == r["step_n"] and (sn == 0 or abs(sw - r["step_win"]) < 1e-12))
            onsets[f"{name}_P{P}"] = a
            table.append(dict(name=name, cell=cell, D=D, s=s, t=t, P=P, valid=bool(vok.get(P, False)),
                              acc=acc.get(P), in_use=use.get(P), nrows=nrows, nall=nall, nok=nok,
                              mirror_ok=bool(same),
                              **{k: r[k] for k in ("ratio", "x_read", "s2", "u", "J_min", "sigma_m", "storage",
                                                   "step_n", "step_win", "top_right", "win_right", "q")},
                              q_bins={str(k): v for k, v in r["q_bins"].items()}))
            print(f"{name} P{P}: mirror {'ok' if same else 'DIFFERS'}", flush=True)
    json.dump(table, open(prefix + ".json", "w"))
    np.savez_compressed(prefix + ".onsets.npz", **onsets)
    print("mirror ok on", sum(r["mirror_ok"] for r in table), "of", len(table))


if __name__ == "__main__":
    main(sys.argv[1:])

"""The race's links at 64 back (d1201's FCXP0K R128 D64, probe_trace2 format) against the ladder's P96 checkpoint at
16/24/32 back (development; post hoc; no line). Same families and classes as judge_1214.links (training targets up to
the evaluation: homes with >= 2 wins, class = the context class most often answered right, second half first), same
designated right home as lean_bound2.py (per (target, context): the right-class home with the highest mean match on
the even evaluation rows; every statistic on the odd rows).
Reported per run: m_R* (designated home's mean match), p_R* (its match < 3/10), the wrong homes' mean, n_W, p_W* (some
wrong home > 3/20), the right-class winner share rc_win, the best right-class home's gain lead over the best wrong one
(P(lead >= 3/20), RaceOrderCertificate's event), right homes per (target, class), acc; and acc / rc_win (q if wrong-class
winners always miss; d1201's evaluation rows carry no per-row outcome).
usage: race64.py d1201 RUN.json ... | race64.py ladder RUN.json ...   (ladder: the P96 checkpoint)"""
import json
import sys
from collections import Counter, defaultdict

import numpy as np

sys.path.insert(0, "/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/studies/d1213_law")
import judge_1214 as J  # noqa: E402


def fam_cls(t_tr, h_tr, c_tr, ok_tr, n_half_mask):
    fam = {int(t): {int(h) for h, cnt in Counter(h_tr[t_tr == t].tolist()).items() if cnt >= 2}
           for t in np.unique(t_tr)}
    cls = {}
    for part in (n_half_mask, np.ones(len(t_tr), bool)):
        ans = defaultdict(Counter)
        for t, h, c, okk in zip(t_tr[part], h_tr[part], c_tr[part], ok_tr[part]):
            if okk:
                ans[(int(t), int(h))][int(c) % 4] += 1
        for key, v in ans.items():
            cls.setdefault(key, v.most_common(1)[0][0])
    return fam, cls


def stats(name, fam, cls, ctx, tgt, win, M, acc):
    des_s = defaultdict(lambda: defaultdict(list))
    for i in range(0, len(ctx), 2):
        t, c = int(tgt[i]), int(ctx[i])
        for h in fam.get(t, ()):
            if (t, h) in cls and cls[(t, h)] == c % 4:
                des_s[(t, c)][h].append(M[i, h])
    des = {k: max(v, key=lambda h: np.mean(v[h])) for k, v in des_s.items() if v}
    dm, below, anyw, wm, nW, rcw, lead, nright = [], [], [], [], [], [], [], []
    for i in range(1, len(ctx), 2):
        t, c = int(tgt[i]), int(ctx[i])
        homes = [h for h in fam.get(t, ()) if (t, h) in cls]
        if not homes or (t, c) not in des:
            continue
        right = [h for h in homes if cls[(t, h)] == c % 4]
        wrong = [h for h in homes if cls[(t, h)] != c % 4]
        h0 = des[(t, c)]
        dm.append(M[i, h0])
        below.append(M[i, h0] < 0.3)
        anyw.append(any(M[i, h] > 0.15 for h in wrong))
        wm.extend(M[i, h] for h in wrong)
        nW.append(len(wrong))
        nright.append(len(right))
        rcw.append(int(win[i]) in right)
        g = J.gain_bar(M[i])
        if wrong:
            lead.append(max(g[h] for h in right) - max(g[h] for h in wrong) >= 0.15 - 1e-9)
    rc = float(np.mean(rcw))
    print(f"{name}: n {len(dm)}; m_R* {np.mean(dm):+.3f}, p_R* {np.mean(below):.3f}; wrong mean {np.mean(wm):+.3f}, "
          f"n_W {np.mean(nW):.1f}, p_W* {np.mean(anyw):.3f}; right homes per onset {np.mean(nright):.2f}; "
          f"P(lead >= 3/20) {np.mean(lead):.3f}; rc_win {rc:.3f}; acc {acc:.3f}; acc/rc_win {acc / rc:.3f}")


def d1201(run):
    js = json.load(open(run))
    d = np.load(run + ".trace.npz")
    seed, depth, P, n_train, n_eval = [int(x) for x in d["meta"]]
    ti = d["tgt_int"]                                    # trial, ctx, ctx_home, tgt, home, rewarded
    tr = ti[ti[:, 0] < n_train]
    curve_ok = np.asarray(js["train_curve"], int)
    t_tr, h_tr, c_tr = tr[:, 3].astype(int), tr[:, 4].astype(int), tr[:, 1].astype(int)
    ok_tr = curve_ok[tr[:, 0].astype(int)]
    fam, cls = fam_cls(t_tr, h_tr, c_tr, ok_tr, tr[:, 0] >= n_train // 2)
    mt = d["match_trial"]
    ev = {int(r[0]): r for r in ti[ti[:, 0] >= n_train]}
    sel = [k for k, t in enumerate(mt) if int(t) >= n_train]
    M = d["match_all"][sel].astype(float)
    rows = np.array([ev[int(mt[k])] for k in sel])
    stats(run.split("/")[-1].replace(".json", "") + f" (D{depth}, P{P}, eval)", fam, cls, rows[:, 1].astype(int),
          rows[:, 3].astype(int), rows[:, 4].astype(int), M, float(js["eval"]["target"]))


def ladder(run, P=96):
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
    fam, cls = fam_cls(t_tr, h_tr, c_tr, ok_tr, tg[sel, 0] >= n // 2)
    rows = d[f"ck{P}_rows"].astype(int)
    M = d[f"ck{P}_match"].astype(float)
    acc = [c for c in law["checkpoints"] if int(c["P"]) == P][0]["eval"]["target"]
    stats(run.split("/")[-1].replace(".json", "") + f" (D{depth}, P{P})", fam, cls, rows[:, 0], rows[:, 1], rows[:, 3], M,
          float(acc))


if __name__ == "__main__":
    kind = sys.argv[1]
    for r in sys.argv[2:]:
        (d1201 if kind == "d1201" else ladder)(r)

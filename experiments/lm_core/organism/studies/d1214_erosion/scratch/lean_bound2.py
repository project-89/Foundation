"""DepthLaw.depth_law at a designated right home (development; REPORTED-style check of 11.214's certificate inputs).

judge_1214.py's REPORTED Lean bound takes m_R as the mean match over EVERY right-class home of the target's family. The
theorem's p_R is the probability that ONE right home (its hypothesis hmR is that home's own mean) is below the lift
edge; any right-class winner answers in the right class. Here, per (target, context) pair, the designated right home
is the right-class home with the highest mean match on one half of the evaluation rows (split by row parity); every
statistic below is measured on the other half, so the designation does not see the rows it is scored on.

Per checkpoint (the last by default) of each run, reported:
  m_R*: the designated home's mean match; p_R* = P(its match < 3/10) measured; liftTail(sigma, m_R*);
  the wrong homes' own means (judge's res) and p_W* = P(some wrong home's match > 3/20) measured; the union bound
  sum_w neutralTail(sigma, m_w);
  q (a right-class winner answers right), acc (eval target);
  the bound at the measured constants: q (1 - liftTail - sum neutralTail - 1e-3), clipped at 0, against acc; and the
  empirical composition q (1 - p_R* - p_W*).
usage: lean_bound2.py RUN.json [ALL]   (ALL: every checkpoint)"""
import json
import math
import sys
from collections import Counter, defaultdict

import numpy as np

sys.path.insert(0, "/Users/parzival/workspace/foundation-organism/experiments/lm_core/organism/studies/d1213_law")
import judge_1214 as J  # noqa: E402


def lift_tail(s, mu):
    return math.exp(-(mu - 0.3) ** 2 / (2 * s * s)) if mu >= 0.3 else 1.0


def neutral_tail(s, mu):
    return math.exp(-(0.15 - mu) ** 2 / (2 * s * s)) if mu <= 0.15 else 1.0


def main(run, every=False):
    js, law = json.load(open(run)), json.load(open(run + ".law.json"))
    d = np.load(run + ".trace.npz")
    depth = int(law["depth"])
    pres = d["pres"]
    tg = pres[pres[:, 1] == depth]
    curve_ok = np.asarray(js["train_curve"], int)
    ctx_of = pres[pres[:, 1] == 0]
    ctx_cue = dict(zip(ctx_of[:, 0].tolist(), ctx_of[:, 2].tolist()))
    cks = law["checkpoints"] if every else law["checkpoints"][-1:]
    for ck in cks:
        P = int(ck["P"])
        if f"ck{P}_rows" not in d.files:
            continue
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
        rows = d[f"ck{P}_rows"].astype(int)
        M = d[f"ck{P}_match"].astype(float)
        ctx, tgt, win, okv = rows[:, 0], rows[:, 1], rows[:, 3], rows[:, 5]
        # designation on even rows: per (t, c), the right-class home with the highest mean match
        sums = defaultdict(lambda: defaultdict(list))
        for i in range(0, len(rows), 2):
            t, c = int(tgt[i]), int(ctx[i])
            for h in fam.get(t, ()):
                if (t, h) in cls and cls[(t, h)] == c % 4:
                    sums[(t, c)][h].append(M[i, h])
        des = {k: max(v, key=lambda h: np.mean(v[h])) for k, v in sums.items() if v}
        # scored on odd rows
        dm, below, anyw, res, nW, q_all, wr = [], [], [], defaultdict(list), [], [], []
        for i in range(1, len(rows), 2):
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
            nW.append(len(wrong))
            for h in homes:
                res[(t, h, cls[(t, h)] == c % 4)].append(M[i, h])
            w_right = int(win[i]) in right
            wr.append(w_right)
            if w_right:
                q_all.append(int(okv[i]))
        resid = [x - np.mean(v) for v in res.values() if len(v) >= 3 for x in v]
        sg = float(np.std(resid))
        mR = float(np.mean(dm))
        # the wrong homes' own means, per (t, h) wrong for the contexts they were scored under
        wmeans = [float(np.mean(v)) for (t, h, isr), v in res.items() if not isr and len(v) >= 3]
        q = float(np.mean(q_all)) if q_all else float("nan")
        acc = float(ck["eval"]["target"])
        # the union term per onset: the mean number of wrong homes times the tail at the mean wrong home's mean is
        # the theorem's form; here sum over the onset's wrong homes of each home's tail, averaged over onsets
        tails_w = {}
        for (t, h, isr), v in res.items():
            if not isr and len(v) >= 3:
                tails_w[(t, h)] = neutral_tail(sg, float(np.mean(v)))
        uw = []
        for i in range(1, len(rows), 2):
            t, c = int(tgt[i]), int(ctx[i])
            homes = [h for h in fam.get(t, ()) if (t, h) in cls]
            if not homes or (t, c) not in des:
                continue
            uw.append(sum(tails_w.get((t, h), 1.0) for h in homes if cls[(t, h)] != c % 4))
        lt, un = lift_tail(sg, mR), float(np.mean(uw))
        bound = max(0.0, q * (1 - lt - un - 1e-3))
        emp = q * (1 - float(np.mean(below)) - float(np.mean(anyw)))
        name = run.split("/")[-1].replace(".json", "")
        print(f"{name} P{P}: m_R* {mR:+.3f} (judge's m_R over all right homes is the mean of every right-class home), "
              f"sigma {sg:.3f}, p_R* {np.mean(below):.3f} vs liftTail {lt:.3f}; wrong homes' means "
              f"{np.mean(wmeans):+.3f} (max {max(wmeans):+.3f}), n_W {np.mean(nW):.1f}, p_W* {np.mean(anyw):.3f} vs "
              f"union {un:.4f}; right-class winner {np.mean(wr):.3f}, q {q:.3f}; acc {acc:.3f}; "
              f"Lean bound {bound:.3f}; empirical q(1-p_R*-p_W*) {emp:.3f}")


if __name__ == "__main__":
    main(sys.argv[1], every=len(sys.argv) > 2)

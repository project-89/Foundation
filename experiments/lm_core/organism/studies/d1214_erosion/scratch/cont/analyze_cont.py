"""Read a continuation's records (OUT.json + OUT.rec.npz; post hoc, no line). For the owners' own-class trials:
  - each wrong answer, and each SLIP (a wrong answer after a right own answer), by the stored answer at the trial's
    start (intact: the right action's component above every other's; flipped otherwise), by the avoidance coupling
    (on / off in the recall) and by co-lighting at the recall (alone, or a co-lit slot whose own unit's answer differs);
  - the right share by recall co-lighting;
  - for flipped slips: the answer writes that reached the owner since its last own trial (rewarded writes toward
    another action, failure cuts of its right action), by whether the owner was routed or a lit bystander;
  - the shared-cut discrepancy counts (cuts).
usage: analyze_cont.py OUT.json"""
import collections
import json
import sys

import numpy as np

out = json.load(open(sys.argv[1]))
z = np.load(sys.argv[1] + ".rec.npz", allow_pickle=True)
tr = z["trials"]                     # i, c, t, reg, act, ok, avoid
blocks, confs = z["blocks"], z["confs"]
rn, rr, rs, r2, r2s = z["recall_n"], z["recall_reg"], z["recall_share"], z["recall_second"], z["recall_second_share"]
W = z["writes"]                      # trial, pos, kind, routed, action
wcut, litn, litf, ownc = z["w_cut"], z["lit_n"], z["lit"], z["own_cut"]
offs = np.concatenate([[0], np.cumsum(litn)])
lits = [tuple(litf[offs[k]:offs[k + 1]].tolist()) for k in range(len(W))]
units = [(int(tr[k, 1]) % 4, int(tr[k, 2])) for k in range(len(tr))]
win = collections.defaultdict(collections.Counter)
right_c = collections.defaultdict(collections.Counter)
for k in range(len(tr)):
    if tr[k, 5] == 1:
        win[units[k]][int(tr[k, 3])] += 1
        right_c[units[k]][int(tr[k, 4])] += 1
owner = {u: c.most_common(1)[0][0] for u, c in win.items()}
right = {u: c.most_common(1)[0][0] for u, c in right_c.items()}
own_of = {h: u for u, h in owner.items()}
print(f"{out['variant']} path {out['path']} from P {out['P0']}: eval {out['eval']['target']:.4f}; trained "
      f"{np.mean(out['curve']):.4f}; owners {dict(sorted(owner.items()))}; right {dict(sorted(right.items()))}")
print("cuts:", out["cuts"])

# per own-class trial of an owner
rows = []
last_ok = {}
for k in range(len(tr)):
    u, h = units[k], int(tr[k, 3])
    if owner.get(u) != h:
        continue
    r_u = right[u]
    row = blocks[k, h, :-1]
    others = np.delete(np.arange(len(row)), r_u)
    intact = bool(row[r_u] > row[others].max())
    colit_other, sec_kind = False, "-"
    if rn[k] > 1 and r2[k] >= 0:
        s2_ = int(r2[k])
        colit_other = int(np.argmax(blocks[k, s2_, :-1])) != r_u        # its own stored answer is not this unit's
        su = own_of.get(s2_)
        sec_kind = ("owner, same unit" if su == u else "owner, same target" if su is not None and su[1] == u[1]
                    else "owner, other target" if su is not None else "not an owner")
    rows.append(dict(k=k, h=h, u=u, ok=int(tr[k, 5]), prev=last_ok.get(h), intact=intact, avoid=int(tr[k, 6]),
                     colit=int(rn[k]) > 1, colit_other=colit_other, sec_kind=sec_kind, share=float(rs[k]),
                     conf=float(confs[k, h])))
    last_ok[h] = int(tr[k, 5])

def table(sel, name):
    c = collections.Counter((("intact" if r["intact"] else "flipped"), ("avoid on" if r["avoid"] == 1 else "avoid off"),
                             ("co-lit, other stored answer" if r["colit_other"] else ("co-lit, same answer" if r["colit"] else "alone")))
                            for r in sel)
    print(f"== {name}: {len(sel)}")
    for key, n in sorted(c.items(), key=lambda x: -x[1]):
        print(f"   {n:4d}  {' / '.join(key)}")

wrong = [r for r in rows if r["ok"] == 0]
print("== the strongest co-lit slot at owners' own-class recalls, by kind (all / at wrong answers):")
ka, kw = collections.Counter(r["sec_kind"] for r in rows if r["colit"]), collections.Counter(r["sec_kind"] for r in rows if r["colit"] and r["ok"] == 0)
for key in sorted(ka):
    print(f"   {key}: {ka[key]} / {kw[key]}")
print(f"   co-lit share of owners' own-class recalls: {np.mean([r['colit'] for r in rows]):.3f} (n {len(rows)})")
slips = [r for r in wrong if r["prev"] == 1]
table(wrong, "owners' own-class wrong answers")
table(slips, "slips (wrong after a right own answer)")
print("== right share by recall co-lighting (owners' own-class trials):")
for name, f in (("alone", lambda r: not r["colit"]), ("co-lit, same answer", lambda r: r["colit"] and not r["colit_other"]),
                ("co-lit, other answer", lambda r: r["colit_other"])):
    s = [r for r in rows if f(r)]
    print(f"   {name}: {np.mean([r['ok'] for r in s]) if s else float('nan'):.3f} (n {len(s)})")
print("== right share by the winner's share of the lit power at the recall:")
for lo, hi in ((0.0, 0.6), (0.6, 0.8), (0.8, 0.95), (0.95, 1.01)):
    s = [r for r in rows if lo <= r["share"] < hi]
    print(f"   [{lo}, {hi}): {np.mean([r['ok'] for r in s]) if s else float('nan'):.3f} (n {len(s)})")

# flipped slips: what reached the owner since its last own trial
print("== flipped slips: answer writes reaching the owner since its previous own trial")
prev_k = {}
seen = collections.Counter()
for r in rows:
    h, k = r["h"], r["k"]
    if r["ok"] == 0 and r["prev"] == 1 and not r["intact"] and h in prev_k:
        i_lo, i_hi = int(tr[prev_k[h], 0]), int(tr[k, 0])
        r_u = right[r["u"]]
        for j in range(len(W)):
            if not (i_lo <= W[j, 0] <= i_hi) or h not in lits[j]:
                continue
            if W[j, 0] == i_lo and W[j, 1] == 2:
                continue            # the previous own trial's own write
            kind = "write" if W[j, 2] == 0 else "cut"
            routed = "routed" if int(W[j, 3]) == h else "bystander"
            toward = ("its right action" if int(W[j, 4]) == r_u else "another action")
            if kind == "cut" and wcut[j] <= 0:
                toward += " (cut 0)"
            seen[(kind, routed, toward)] += 1
    prev_k[h] = k
for key, n in sorted(seen.items(), key=lambda x: -x[1]):
    print(f"   {n:4d}  {' / '.join(key)}")

# the linear recall: the mouth's score for action j as the activity-weighted sum of the lit slots' stored answers
# (only the winner and the strongest other lit slot are recorded), against the action actually produced
print("== the linear recall (owners' own-class trials): predicted action = argmax_j (a_h v_h,j + a_s v_s,j)")
for wname, wf in (("power", lambda x: x), ("amplitude", lambda x: np.sqrt(max(x, 0.0)))):
    agree = collections.Counter()
    for r in rows:
        k, h = r["k"], r["h"]
        v = blocks[k, h, :-1].astype(float) * wf(rs[k])
        if rn[k] > 1 and r2[k] >= 0 and r2s[k] > 0:
            v = v + blocks[k, int(r2[k]), :-1].astype(float) * wf(r2s[k])
        pred = int(np.argmax(v))
        kind = "co-lit" if rn[k] > 1 else "alone"
        agree[(kind, "right" if r["ok"] else "wrong", pred == int(tr[k, 4]))] += 1
    for kind in ("alone", "co-lit"):
        for oc in ("right", "wrong"):
            n_ = agree[(kind, oc, True)] + agree[(kind, oc, False)]
            if n_:
                print(f"   {wname:9s} {kind:6s} {oc}: predicted the produced action {agree[(kind, oc, True)]}/{n_}")

# the strongest co-lit slot at each owner's own-class recall, by ROLE (from the diagnostic's trace of the same run:
# the presentation kind each home wins most), and the right share by that role and by the winner's power share
import os as _os
_diag = _os.path.join(_os.path.dirname(_os.path.abspath(sys.argv[1])), "..", "diag", "L16_106_t0_diag.json.trace.npz")
if _os.path.exists(_diag):
    _tz = np.load(_diag, allow_pickle=True)
    _p = np.asarray(_tz["pres"]); _dep = int(np.asarray(_tz["meta"])[2])
    _rc = collections.defaultdict(collections.Counter)
    for _q in range(len(_p)):
        _rc[int(_p[_q, 3])][0 if _p[_q, 1] == 0 else (2 if _p[_q, 1] == _dep else 1)] += 1
    _role = {h: c.most_common(1)[0][0] for h, c in _rc.items()}
    _RN = ("context home", "filler home", "target home")
    tab = collections.defaultdict(lambda: [0, 0])
    for r in rows:
        k = r["k"]
        key = "alone" if not r["colit"] else _RN[_role.get(int(r2[k]), 2)]
        lo = 0 if tr[k, 0] < 16 * 208 else 1
        tab[(lo, key)][0] += 1
        tab[(lo, key)][1] += r["ok"]
    print("== owners' own-class recalls by the strongest co-lit slot's role: right share (n), P 160-208 | P 208-256")
    for key in ("alone",) + _RN:
        a, b = tab[(0, key)], tab[(1, key)]
        print(f"   {key}: {a[1] / a[0] if a[0] else float('nan'):.3f} ({a[0]}) | {b[1] / b[0] if b[0] else float('nan'):.3f} ({b[0]})")
    sh = [(r["share"], r["ok"]) for r in rows if r["colit"]]
    if sh:
        sh = np.array(sh)
        for lo_, hi_ in ((0, 0.5), (0.5, 0.7), (0.7, 0.9), (0.9, 1.01)):
            m = (sh[:, 0] >= lo_) & (sh[:, 0] < hi_)
            print(f"   co-lit, winner's power share in [{lo_}, {hi_}): right {sh[m, 1].mean() if m.any() else float('nan'):.3f} (n {int(m.sum())})")

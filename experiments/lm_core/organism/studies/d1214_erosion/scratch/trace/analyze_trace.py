"""Read a recall trace (recall_trace.py; post hoc, no line). Per target recall whose winner is its unit's owner:
  - when the first filler slot lights (power above the lit threshold) and what it stores; when the winner goes out;
    when the mouth's leading action (the largest |c_j^H m|) settles on the action produced;
  - at wrong answers: does the first lit filler store the produced action, and does it light BEFORE the mouth leads
    with that action (ignition first) or after (the mouth first)?
  - at the recall's start: each filler slot's drive by the mouth, norm x |c_b^H m0| (its stored action b), the largest
    over fillers storing a wrong action against the largest storing the right one, by outcome;
  - the drive at which filler slots light: for each filler slot and recall, its start drive and whether it lit.
usage: analyze_trace.py TRACE.npz [DIAG_TRACE.npz]"""
import collections
import os
import sys

import numpy as np

z = np.load(sys.argv[1])
rows, start, traj, blocks = z["rows"], z["start"], z["traj"], z["blocks"]
every, first_steps, rec_every, thr = int(z["every"]), int(z["first_steps"]), int(z["rec_every"]), float(z["lit_threshold"])
R = blocks.shape[0]
nA = blocks.shape[1] - 1
n1 = first_steps // every
tsteps = np.concatenate([np.arange(1, n1 + 1) * every, first_steps + np.arange(1, traj.shape[1] - n1 + 1) * rec_every])
diag = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "..", "diag",
                                                           "L16_106_t0_diag.json.trace.npz")
tz = np.load(diag, allow_pickle=True)
p = np.asarray(tz["pres"]); dep = int(np.asarray(tz["meta"])[2])
rc = collections.defaultdict(collections.Counter)
for q in range(len(p)):
    rc[int(p[q, 3])][0 if p[q, 1] == 0 else (2 if p[q, 1] == dep else 1)] += 1
role = {h: c.most_common(1)[0][0] for h, c in rc.items()}
fill = np.array([role.get(s, -1) == 1 for s in range(R)])
stored = blocks[:, :-1].argmax(axis=1)
norm = blocks[:, -1]
units = [(int(r[0]) % 4, int(r[1])) for r in rows]
win, rightc = collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter)
for k, r in enumerate(rows):
    if r[4]:
        win[units[k]][int(r[2])] += 1
        rightc[units[k]][int(r[3])] += 1
owner = {u: c.most_common(1)[0][0] for u, c in win.items()}
right = {u: c.most_common(1)[0][0] for u, c in rightc.items()}
print(f"{os.path.basename(sys.argv[1])}: {len(rows)} target recalls, accuracy {rows[:, 4].mean():.4f}; lit threshold "
      f"{thr}; filler slots {int(fill.sum())} (norms {np.round(np.sort(norm[fill])[::-1], 2).tolist()})")
order = collections.Counter()
first_store = collections.Counter()
t_first = collections.defaultdict(list)
drive_tab = []
lit_drive = []
for k, r in enumerate(rows):
    u, w, act, ok = units[k], int(r[2]), int(r[3]), int(r[4])
    if owner.get(u) != w:
        continue
    rr = right[u]
    pw = traj[k][:, :R]
    ov = traj[k][:, R:R + nA]
    lead = ov.argmax(axis=1)
    lit_f = (pw[:, fill] > thr)
    fidx = np.flatnonzero(fill)
    any_lit = lit_f.any(axis=1)
    tf = int(np.argmax(any_lit)) if any_lit.any() else None
    s_lead = None                                         # the first sample from which the mouth leads with `act` to the end
    for q in range(len(lead) - 1, -1, -1):
        if lead[q] != act:
            s_lead = q + 1
            break
    else:
        s_lead = 0
    w_out = np.flatnonzero(pw[:, w] <= thr)
    tw = int(w_out[0]) if len(w_out) else None
    if tf is not None:
        cand = fidx[lit_f[tf]]
        fslot = int(cand[np.argmax(pw[tf, cand])])
        st = int(stored[fslot])
        first_store[(ok, "produced" if st == act else "right" if st == rr else "other")] += 1
        t_first[ok].append(tsteps[tf])
        if not ok:
            order[("filler lights first" if tf < s_lead else "mouth leads first" if s_lead < tf else "same sample")] += 1
    else:
        first_store[(ok, "no filler lit")] += 1
    # the start: each filler's drive by the mouth
    m0 = start[k][R:R + nA]
    dr = norm[fill] * m0[stored[fill]]
    sf = stored[fill]
    dw = dr[sf != rr].max() if np.any(sf != rr) else 0.0
    dright = dr[sf == rr].max() if np.any(sf == rr) else 0.0
    drive_tab.append((ok, dw, dright, float(start[k][R + nA]), float(start[k][w])))
    lit_ever = (pw[:, fill] > thr).any(axis=0)
    for j, s in enumerate(fidx):
        lit_drive.append((float(dr[j]), bool(lit_ever[j]), int(stored[s] == rr)))
print("the first filler slot to light, by outcome and what it stores:", dict(sorted(first_store.items(), key=str)))
for ok_ in (1, 0):
    if t_first[ok_]:
        print(f"   {'right' if ok_ else 'wrong'}: first filler lights at step median {np.median(t_first[ok_]):.0f} "
              f"(quartiles {np.percentile(t_first[ok_], 25):.0f}-{np.percentile(t_first[ok_], 75):.0f})")
print("at wrong answers, the order:", dict(order))
D = np.array(drive_tab)
for ok_ in (1, 0):
    sel = D[:, 0] == ok_
    if sel.any():
        print(f"   {'right' if ok_ else 'wrong'} ({int(sel.sum())}): start drive, largest wrong-action filler "
              f"{np.median(D[sel, 1]):.2f}, largest right-action filler {np.median(D[sel, 2]):.2f}; wrong > right in "
              f"{np.mean(D[sel, 1] > D[sel, 2]):.2f}; mouth power {np.median(D[sel, 3]):.2f}, winner power "
              f"{np.median(D[sel, 4]):.2f}")
L = np.array(lit_drive)
edges = np.quantile(L[:, 0], np.linspace(0, 1, 9))
print("filler slots: start drive bin -> share that lit during the recall (n)")
for a, b in zip(edges[:-1], edges[1:]):
    sel = (L[:, 0] >= a) & (L[:, 0] <= b)
    print(f"   [{a:6.2f}, {b:6.2f}]: {L[sel, 1].mean():.3f} ({int(sel.sum())})")

# ---- the certificate's quantities (MouthCapture.lean) ----------------------------------------------------------------
LIT = 2 * 0.526 ** 2
RT = 0.5257
col = norm / np.sqrt(2.0)                       # rank-one blocks spread evenly over the slot's two units (blocks_svd.py)
pw_start, pw_min_pre, m_max_pre, at_light = [], [], [], []
for k, r in enumerate(rows):
    u, w, act, ok = units[k], int(r[2]), int(r[3]), int(r[4])
    if owner.get(u) != w:
        continue
    pw = traj[k][:, :R]
    ov = traj[k][:, R:R + nA]
    mp = traj[k][:, R + nA]
    lit_f = (pw[:, fill] > thr).any(axis=1)
    tf = int(np.argmax(lit_f)) if lit_f.any() else len(pw)
    pre = slice(0, max(tf, 1))
    pw_start.append(float(start[k][w]))
    pw_min_pre.append(float(pw[pre, w].min()))
    m_max_pre.append(float(np.sqrt(max(float(start[k][R + nA]), float(mp[pre].max())))))
    if tf < len(pw):
        fidx = np.flatnonzero(fill)
        cand = fidx[pw[tf, fill] > thr]
        s = int(cand[np.argmax(pw[tf, cand])])
        q = max(tf - 1, 0)                           # the sample before it lit
        omega = float(ov[q, stored[s]])
        bar = RT * 8 * (float(pw[q, w]) - LIT)
        at_light.append((ok, int(stored[s] == act), col[s], omega, col[s] * omega, bar, float(pw[q, w])))
pw_start, pw_min_pre, m_max_pre = map(np.array, (pw_start, pw_min_pre, m_max_pre))
print(f"winner's power at the recall's start: median {np.median(pw_start):.2f} (5% {np.percentile(pw_start, 5):.2f}); "
      f"its minimum before any filler lights: median {np.median(pw_min_pre):.2f} (5% {np.percentile(pw_min_pre, 5):.2f}, "
      f"min {pw_min_pre.min():.2f})")
print(f"mouth's norm before any filler lights: median {np.median(m_max_pre):.2f}, 95% {np.percentile(m_max_pre, 95):.2f}, "
      f"max {m_max_pre.max():.2f}")
if at_light:
    a = np.array(at_light)
    for ok_ in (1, 0):
        sel = a[:, 0] == ok_
        if sel.any():
            print(f"   {'right' if ok_ else 'wrong'} ({int(sel.sum())}): the first lit filler, the sample before: column norm "
                  f"{np.median(a[sel, 2]):.2f}, mouth overlap with its action {np.median(a[sel, 3]):.2f} (quartiles "
                  f"{np.percentile(a[sel, 3], 25):.2f}-{np.percentile(a[sel, 3], 75):.2f}), drive bound col x overlap "
                  f"{np.median(a[sel, 4]):.1f} against the winner's bar r_th 8 (P - LIT) {np.median(a[sel, 5]):.1f} "
                  f"(winner power {np.median(a[sel, 6]):.2f}); stores the produced action {a[sel, 1].mean():.2f}")

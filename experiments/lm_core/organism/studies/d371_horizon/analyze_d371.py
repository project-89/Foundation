"""d371's readings (DESIGN 11.140; development, no lines), from trace_d371.py's T_d{DEPTH}_{SEED}.npz files.
  T1 the composition: at the targets' onsets, the share of the reading's power on the bells of the current context's
     slots, the other contexts' slots, the fillers' slots, the targets' slots and the rest, by rate;
  T2 the information: two linear readouts of the class (context mod 4) from the normalized reading, nearest centroid
     and ridge, fit on the even evaluation trials and tested on the odd (and the reverse); also from the contexts' bells
     alone and from each rate alone;
  T3 the rows: for the slots that served the targets, the rows' weight on each group of bells and each rate; the match
     at the slot's home class against the other classes; how often the answering slot's match is above the gain bar.
The groups are read from the normal evaluation: a slot belongs to the contexts (fillers, targets) if a context (filler,
target) engaged it there; the priority is current context > other contexts > fillers > targets > rest.
usage: python3 analyze_d371.py TRACE_DIR"""
import glob
import os
import re
import sys

import numpy as np

GROUPS = ("now", "other ctx", "fillers", "targets", "rest")


def roles(z):
    """Per trial, the role of each bank unit's slot (an index into GROUPS), and the slot sets."""
    ctx, ctx_reg, slot = z["ctx"], z["ctx_reg"], z["bank_slot"]
    ctx_slots = {int(c): set(int(m) for m in ctx_reg[ctx == c]) for c in np.unique(ctx)}
    all_ctx = set().union(*ctx_slots.values())
    fill = set(int(m) for m in z["fill_reg"].ravel())
    tgt = set(int(m) for m in z["reg"])
    base = np.full(slot.shape, 4)
    for g, s in ((3, tgt), (2, fill), (1, all_ctx)):
        base[np.isin(slot, list(s))] = g
    per_trial = np.repeat(base[None, :], len(ctx), axis=0)
    for i, c in enumerate(ctx):
        per_trial[i, np.isin(slot, list(ctx_slots[int(c)]))] = 0
    return per_trial, all_ctx, fill, tgt


def readouts(X, y):
    """Nearest-centroid and ridge accuracy, fit on even trials and tested on odd, and the reverse (mean)."""
    n = len(y)
    idx = np.arange(n)
    nc, rd = [], []
    for tr, te in ((idx % 2 == 0, idx % 2 == 1), (idx % 2 == 1, idx % 2 == 0)):
        classes = np.unique(y[tr])
        cent = np.array([X[tr][y[tr] == k].mean(axis=0) for k in classes])
        d2 = ((X[te][:, None, :] - cent[None, :, :]) ** 2).sum(axis=2)
        nc.append(float(np.mean(classes[np.argmin(d2, axis=1)] == y[te])))
        A = np.hstack([X[tr], np.ones((tr.sum(), 1))])
        Y = (y[tr][:, None] == classes[None, :]).astype(float)
        G = A.T @ A
        lam = 1e-2 * np.trace(G) / G.shape[0]
        W = np.linalg.solve(G + lam * np.eye(G.shape[0]), A.T @ Y)
        B = np.hstack([X[te], np.ones((te.sum(), 1))])
        rd.append(float(np.mean(classes[np.argmax(B @ W, axis=1)] == y[te])))
    return float(np.mean(nc)), float(np.mean(rd))


def unit(X):
    n = np.linalg.norm(X, axis=1, keepdims=True)
    return np.divide(X, n, out=np.zeros_like(X), where=n > 0)


def main(d):
    files = glob.glob(os.path.join(d, "T_d*_*.npz"))
    key = lambda p: tuple(int(v) for v in re.findall(r"T_d(\d+)_(\d+)\.npz", p)[0])
    for path in sorted(files, key=key):
        depth, seed = key(path)
        z = np.load(path)
        raw, cls, slot = z["raw"], z["cls"], z["bank_slot"]
        rates = z["bank_rates"]
        rate_set = sorted(set(rates.tolist()), reverse=True)
        q = np.array([rate_set.index(r) for r in rates])
        role, all_ctx, fill, tgt = roles(z)
        print(f"== DEPTH {depth}, seed {seed}: traced targets {z['right'].mean():.3f} "
              f"({'identical to d369' if bool(z['identical']) else 'NOT IDENTICAL to d369'}); slots: contexts "
              f"{len(all_ctx)}, fillers {len(fill)}, targets {len(tgt)}")
        # T1
        p = raw ** 2
        tot = p.sum(axis=1)
        share = np.array([[(p[i] * (role[i] == g)).sum() / tot[i] for g in range(len(GROUPS))]
                          for i in range(len(p))]).mean(axis=0)
        print("  T1 share of the reading's power: " + ", ".join(f"{g} {s:.3f}" for g, s in zip(GROUPS, share)))
        for g in (0, 2):
            by_rate = [float(np.mean([(p[i] * ((role[i] == g) & (q == k))).sum() / tot[i] for i in range(len(p))]))
                       for k in range(len(rate_set))]
            print(f"     {GROUPS[g]} by rate (1, 1/3, ...): " + " ".join(f"{v:.3f}" for v in by_rate))
        # T2
        X = unit(raw)
        whole = readouts(X, cls)
        cmask = np.isin(slot, list(all_ctx))
        only_ctx = readouts(unit(raw[:, cmask]), cls)
        per_rate = [readouts(unit(raw[:, q == k]), cls) for k in range(len(rate_set))]
        print(f"  T2 class readout (nearest centroid / ridge; chance 0.25): whole {whole[0]:.2f} / {whole[1]:.2f}; "
              f"contexts' bells alone {only_ctx[0]:.2f} / {only_ctx[1]:.2f}")
        print("     each rate alone: " + "; ".join(f"{k}: {a:.2f} / {b:.2f}" for k, (a, b) in enumerate(per_rate)))
        # T3
        nb = len(slot)
        W = z["ctx_w"][:, :nb]
        base_role = role[0].copy()
        base_role[base_role == 0] = 1                       # for the rows, every context slot is a context slot
        rows = [m for m in sorted(tgt)]
        wshare = []
        for m in rows:
            w2 = W[m] ** 2
            s = w2.sum()
            if s > 0:
                wshare.append([w2[base_role == g].sum() / s for g in range(1, len(GROUPS))])
        wshare = np.mean(wshare, axis=0) if wshare else np.full(len(GROUPS) - 1, np.nan)
        wn = np.mean([np.linalg.norm(W[m]) for m in rows]) if rows else float("nan")
        ctx_rate = []
        for m in rows:
            w2 = W[m] ** 2
            s = w2[base_role == 1].sum()
            if s > 0:
                ctx_rate.append([w2[(base_role == 1) & (q == k)].sum() / s for k in range(len(rate_set))])
        ctx_rate = np.mean(ctx_rate, axis=0) if ctx_rate else np.full(len(rate_set), np.nan)
        print(f"  T3 target rows ({len(rows)} slots, mean |W| {wn:.2f}): weight share on "
              + ", ".join(f"{g} {s:.3f}" for g, s in zip(GROUPS[1:], wshare)))
        print("     their context part by rate: " + " ".join(f"{v:.3f}" for v in ctx_rate))
        reg, match, tg = z["reg"], z["match"], z["tgt"]
        home, other = [], []
        for m in rows:
            for t in np.unique(tg):
                sel = (reg == m) & (tg == t)
                if sel.sum() < 5:
                    continue
                h = np.bincount(cls[sel], minlength=4).argmax()
                at_t = tg == t
                means = {k: match[at_t & (cls == k), m].mean() for k in range(4) if np.any(at_t & (cls == k))}
                home.append(means[h])
                other.append(max(v for k, v in means.items() if k != h))
        bar = float(z["gain_bar"])
        lifted = match[np.arange(len(reg)), reg] > bar
        right = z["right"]
        acc_l = right[lifted].mean() if lifted.any() else float("nan")
        acc_n = right[~lifted].mean() if (~lifted).any() else float("nan")
        print(f"     match at home {np.mean(home):.3f} against the best other class {np.mean(other):.3f} "
              f"(margin {np.mean(np.array(home) - np.array(other)):+.3f}; bar {bar:.2f}); answering slot above the bar on "
              f"{lifted.mean():.2f} of trials (right {acc_l:.2f} there, {acc_n:.2f} below)")


if __name__ == "__main__":
    main(sys.argv[1])

"""Post hoc, stored files only (no run): the reading of the bells at a target's onset, which the probe stored for every
fourth training sequence (train_reading: 6 bands x 128 homes, unit norm; train_roles marks the context's home with 2).
For each life and context, in the first and the last 1,024 sequences:
 (a) the share of the reading's energy that sits on the context's own home (all six bands);
 (b) how often a reading is nearer (cosine) to the mean reading of its own context than to that of any other context,
     the reading itself left out of its own mean (chance 1 in 8).
usage: reading_355.py D1354 D1352 D1256 NAME..."""
import json, sys
import numpy as np
r54, r52, r56 = (a + "/runs" for a in sys.argv[1:4])
def where(n):
    if n.startswith("PM32"): return r56
    if n.startswith(("FK", "PK")) or n in ("B107_t3", "B107_t4"): return r54
    return r52
for n in sys.argv[4:]:
    z = np.load(f"{where(n)}/{n}.json.trace.npz"); tt = z["train_tgt"]; rd = z["train_reading"].astype(float); roles = z["train_roles"]
    trial, ctx, rew = tt[:, 0], tt[:, 1], tt[:, 4]
    print(f"{n}: rows {len(tt)}; reading {rd.shape}")
    for lab, sel in (("first 1,024 sequences", trial < 1024), ("last 1,024", trial >= 3072)):
        idx = np.flatnonzero(sel); R = rd[idx]; C = ctx[idx]
        share, sep, right, homes = [], [], [], []
        for k in range(8):
            ik = idx[C == k]
            s = []
            for i in ik:
                h = np.flatnonzero(roles[i] == 2)
                s.append(float(sum((rd[i].reshape(6, 128)[:, hh] ** 2).sum() for hh in h)) if len(h) else np.nan)
            share.append(np.nanmean(s)); right.append(rew[ik].mean())
            hs = [int(np.flatnonzero(roles[i] == 2)[0]) for i in ik if (roles[i] == 2).any()]
            homes.append(max(set(hs), key=hs.count) if hs else -1)
        cents = np.array([R[C == k].sum(axis=0) for k in range(8)]); cnt = np.array([(C == k).sum() for k in range(8)])
        ok = np.zeros(8); tot = np.zeros(8)
        for j, i in enumerate(idx):
            k = C[j]; m = cents.copy().astype(float); m[k] = m[k] - R[j]
            m = m / np.maximum(np.linalg.norm(m, axis=1, keepdims=True), 1e-12)
            ok[k] += int(np.argmax(m @ R[j]) == k); tot[k] += 1
        print(f"   {lab}: context home  " + " ".join(f"{h:5d}" for h in homes))
        print(f"      (a) energy on the context's home: " + " ".join(f"{x:5.2f}" for x in share))
        print(f"      (b) nearest to its own context:   " + " ".join(f"{x:5.2f}" for x in ok / np.maximum(tot, 1)))
        print(f"      targets right (these rows):       " + " ".join(f"{x:5.2f}" for x in right))

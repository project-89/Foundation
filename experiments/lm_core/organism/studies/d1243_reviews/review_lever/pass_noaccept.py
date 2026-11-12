"""Passive: in the saved post-training key-step passes (16 per combination, 8,448 presentations, after P 512), count the
presentations whose search accepted nothing, by the cue's role, on the six lever organisms. Reads ks/*.hooked.npz
(replay.py's pres format: trial, pos, cue, action, rewarded, accepted, counters...) and steps.npz (own cues, K)."""
import glob
import json
import os
import numpy as np

KS = "/Users/parzival/workspace/foundation-runs/d1233/ks"
for f in sorted(glob.glob(f"{KS}/KL32_*.hooked.npz")):
    name = os.path.basename(f).replace(".hooked.npz", "")
    z = np.load(f, allow_pickle=True)
    p = z["pres"]
    counters = list(z["counters"])
    s = np.load(f"{KS}/{name}.steps.npz", allow_pickle=True)
    K = int(s["K"])
    fillers = set(int(x) for x in s["fillers"])
    acc = p[:, 5]
    cue = p[:, 2]
    role = np.where(cue < K, "context", np.where(cue < K + 2, "target", "filler"))
    bad = acc == 0
    by = {r: (int((bad & (role == r)).sum()), int((role == r).sum())) for r in ("context", "filler", "target")}
    # counters at the end minus start of the pass
    ci = {c: 6 + i for i, c in enumerate(counters)}
    d = {c: int(p[-1, ci[c]] - p[0, ci[c]]) for c in counters if c in ("searches", "no_accept", "recruit_none",
                                                                       "sibling_failures", "novelty_races")}
    # own-cue table at start: hearings of homes whose own cue is a failing cue
    start = s["start"]  # home, own, n, along, off, r, in_use
    fails = []
    for i in np.flatnonzero(bad):
        q = int(cue[i])
        homes = start[start[:, 1] == q]
        fails.append((int(p[i, 0]), int(p[i, 1]), q, role[i], [int(h) for h in homes[:, 0]],
                      [round(float(n)) for n in homes[:, 2]]))
    print(f"{name}: presentations {len(p)}, accept-nothing {int(bad.sum())} by role {by}; counters over pass {d}")
    for fl in fails[:12]:
        print("    trial", fl[0], "pos", fl[1], "cue", fl[2], fl[3], "own homes", fl[4], "their hearings", fl[5])

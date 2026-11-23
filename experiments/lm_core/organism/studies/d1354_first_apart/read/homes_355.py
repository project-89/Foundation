"""Post hoc, stored files only (no run): for every context cue of every stored life with these settings, how its
presentations are shared between homes, and when its targets are learned in training.
For each life and context: homes that took the cue at least 5 times over the life; the main home's share of its 512
presentations; the share in the first 1,024 sequences; the first block of 256 sequences in which the targets after
that context reach 0.90 ("-" never). A context is called 'two-homed' when the main home's share is below 0.95.
usage: homes_355.py D1354 D1352 D1256"""
import glob, json, os, sys
from collections import Counter
import numpy as np
r54, r52, r56 = (a + "/runs" for a in sys.argv[1:4])
L = {f"B107_t{t}": r52 for t in (0, 1, 2)} | {f"B107_t{t}": r54 for t in (3, 4)} | {f"F107_t{t}": r52 for t in (0, 1, 2)}
L |= {f"{a}107_t{t}": r54 for a in ("FK", "PK") for t in range(6)}
L |= {os.path.basename(p)[:-len(".json.law.json")]: r56 for p in sorted(glob.glob(r56 + "/PM32_*.json.law.json"))}
arm = lambda n: n.split("107")[0] if "107" in n else "PM32"
order = sorted(L, key=lambda n: (["B", "PM32", "F", "FK", "PK"].index(arm(n)), n))
rows = []
for n in order:
    pres = np.load(f"{L[n]}/{n}.json.trace.npz")["pres"]; tc = np.array(json.load(open(f"{L[n]}/{n}.json"))["train_curve"])
    ctx = pres[pres[:, 1] == 0]; c = ctx[:, 2]; h = ctx[:, 3]; blk = np.arange(4096) // 256
    line = []
    for k in range(8):
        sel = c == k
        cnt = Counter(h[sel].tolist()); main, m = cnt.most_common(1)[0]
        early = Counter(h[sel & (np.arange(4096) < 1024)].tolist())
        n_homes5 = sum(1 for v in cnt.values() if v >= 5)
        acc = [tc[(blk == b) & sel].mean() for b in range(16)]
        fb = next((b + 1 for b in range(16) if acc[b] >= 0.90), None)
        share = m / sel.sum(); eshare = early.get(main, 0) / max(sum(early.values()), 1)
        first_home = int(h[sel][0]); n_first = cnt.get(first_home, 0)
        rows.append((n, arm(n), k, len(cnt), n_homes5, share, eshare, fb, main == first_home))
        line.append(f"{k}:{len(cnt)}h/{share:.2f}/{'-' if fb is None else fb}{'' if main == first_home else '*'}")
    print(f"   {n}: " + "  ".join(line))
print("(context: homes ever / main home's share / first block at 0.90; * = the main home is not the cue's first home)")
print()
for label, sel in (("as built (B and PM32)", lambda r: r[1] in ("B", "PM32")), ("changed order, reads kept (FK, PK)", lambda r: r[1] in ("FK", "PK")),
                   ("changed order with the fault (F)", lambda r: r[1] == "F")):
    R = [r for r in rows if sel(r)]
    for name, f in (("one home (share 1.00, one home ever)", lambda r: r[3] == 1), ("a second home, hardly used (share >= 0.95)", lambda r: r[3] > 1 and r[5] >= 0.95),
                    ("shared (share < 0.95)", lambda r: r[5] < 0.95)):
        S = [r for r in R if f(r)]
        fb = [17 if r[7] is None else r[7] for r in S]
        if S:
            print(f"   {label}; {name}: {len(S)} contexts; first block at 0.90: median {np.median(fb):.1f}, mean {np.mean(fb):.2f}, "
                  f"12 or later: {sum(x >= 12 for x in fb)}; never: {sum(r[7] is None for r in S)}")
    S1 = [r for r in R if r[3] > 1 and not r[8]]; S2 = [r for r in R if r[3] > 1 and r[8]]
    for name, S in (("more than one home ever, main home is NOT the first home", S1), ("more than one home ever, main home IS the first home", S2)):
        fb = [17 if r[7] is None else r[7] for r in S]
        if S:
            print(f"   {label}; {name}: {len(S)} contexts; first block at 0.90: median {np.median(fb):.1f}, mean {np.mean(fb):.2f}, 12 or later: {sum(x >= 12 for x in fb)}")

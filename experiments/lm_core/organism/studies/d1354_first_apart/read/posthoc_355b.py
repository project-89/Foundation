"""Post hoc, after the one read of 11.354 and after the reviewers' reports: my own recount of what the adversary found,
from the stored JSON, trace and snapshot files. No line. Nothing here was registered.
(1) the evaluation by combination: each life's lowest combination (of 24) and how many are below 21.
(2) training targets by context, in 16 blocks of 256 sequences: for each life the block in which each context first
    reaches 0.90 ("-" = never), and the life's slowest context.
(3) which home took each of the first presentations of the context cue that is filed twice at the start, by path and arm.
(4) the exact training blocks (not the reader's two decimals): first block at 0.95 or more; arm means of blocks 10 and 16.
(5) outcomes that reach one home other than the routed one, after 1,536 and 2,560 sequences and at the end.
usage: posthoc_355b.py D1354 D1352 D1256"""
import glob, json, os, sys
from collections import Counter
import numpy as np
r54, r52, r56 = (a + "/runs" for a in sys.argv[1:4])
L = {f"B107_t{t}": r52 for t in (0, 1, 2)} | {f"B107_t{t}": r54 for t in (3, 4)} | {f"F107_t{t}": r52 for t in (0, 1, 2)}
L |= {f"{a}107_t{t}": r54 for a in ("FK", "PK") for t in range(6)}
PM = {os.path.basename(p)[:-len(".json.law.json")]: r56 for p in sorted(glob.glob(r56 + "/PM32_*.json.law.json"))}
ALL = L | PM
arm = lambda n: n.split("107")[0] if "107" in n else "PM32"
order = sorted(ALL, key=lambda n: (["B", "PM32", "F", "FK", "PK"].index(arm(n)), n))
J = {n: json.load(open(f"{ALL[n]}/{n}.json")) for n in ALL}

print("(1) evaluation by combination (24 each, 16 combinations): lowest count; combinations below 21 of 24; the eval target")
for n in order:
    bc = J[n]["eval"]["by_combo"]
    c = {k: round(v * 24) for k, v in bc.items()}
    low = {k: v for k, v in c.items() if v < 21}
    print(f"   {n}: lowest {min(c.values())}; below 21: {low or 'none'}; target {J[n]['eval']['target']:.4f}")

print("(2) training targets by context: first block of 256 sequences at 0.90 or more, contexts 0..7; slowest")
first = {}
for n in order:
    tp = f"{ALL[n]}/{n}.json.trace.npz"
    if not os.path.exists(tp):
        print(f"   {n}: no trace"); continue
    z = np.load(tp); pres = z["pres"]; tc = np.array(J[n]["train_curve"])
    ctx = pres[pres[:, 1] == 0]
    assert len(ctx) == len(tc) == 4096 and (ctx[:, 0] == np.arange(4096)).all()
    c = ctx[:, 2]; blk = np.arange(4096) // 256
    acc = np.array([[tc[(blk == b) & (c == k)].mean() for b in range(16)] for k in range(8)])
    fb = [next((b + 1 for b in range(16) if acc[k, b] >= 0.90), None) for k in range(8)]
    first[n] = (fb, acc)
    worst = max(range(8), key=lambda k: 99 if fb[k] is None else fb[k])
    print(f"   {n}: " + " ".join("-" if x is None else str(x) for x in fb) + f" ; slowest context {worst}: "
          + " ".join(f"{x:.2f}" for x in acc[worst]))

print("(3) the home that took the context cue of sequence 0 at its first twelve presentations (sequence:home)")
for n in order:
    tp = f"{ALL[n]}/{n}.json.trace.npz"
    if not os.path.exists(tp): continue
    pres = np.load(tp)["pres"]; ctx = pres[pres[:, 1] == 0]
    k0 = ctx[0, 2]; rows = ctx[ctx[:, 2] == k0]
    homes = Counter(rows[:, 3].tolist()).most_common(3)
    print(f"   {n}: context {k0}: " + " ".join(f"{int(s)}:{int(h)}" for s, h in rows[:8, [0, 3]]) + f" ; over the life: {homes}")

print("(4) exact training blocks: first block at 0.95 or more; block 10 (sequences 2,304 to 2,559); block 16")
bl = {n: [float(np.mean(J[n]["train_curve"][i:i + 256])) for i in range(0, 4096, 256)] for n in order}
for n in order:
    f = next((i + 1 for i, x in enumerate(bl[n]) if x >= 0.95), None)
    print(f"   {n}: first {f}; block 10 {bl[n][9]:.4f}; block 16 {bl[n][15]:.4f}")
for a in ("B", "PM32", "F", "FK", "PK"):
    ns = [n for n in order if arm(n) == a]
    print(f"   {a}: block 10 mean {np.mean([bl[n][9] for n in ns]):.4f}; block 16 mean {np.mean([bl[n][15] for n in ns]):.4f}")
    if a in ("B", "FK", "PK") and all(n in first for n in ns):
        # the same without the context cue of sequence 0 on path 2 is not computed here; see the reviewers' s5_arrival
        pass

print("(5) outcomes that reach one home other than the routed one: after 1,536 and 2,560 sequences, and at the end")
for n in order:
    end = J[n]["stats"].get("outcome_lit_other", 0)
    sp = f"{ALL[n]}/{n}.json.snaps.json"; lw = f"{ALL[n]}/{n}.json.law.json"
    mid = None
    if os.path.exists(sp):
        s = {x["sequences"]: x["stats"].get("outcome_lit_other", 0) for x in json.load(open(sp))["snaps"]}
        mid = (s.get(1536), s.get(2560))
    elif os.path.exists(lw):
        law = json.load(open(lw)); cks = law.get("checkpoints", law)
        try:
            byp = {int(c["per_combo"]): c["stats"].get("outcome_lit_other", 0) for c in (cks if isinstance(cks, list) else cks.values())}
            mid = (byp.get(96), byp.get(160))
        except Exception as e:
            mid = f"law file not read ({type(e).__name__})"
    print(f"   {n}: {mid}; end {end}")
